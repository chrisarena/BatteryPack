#!/usr/bin/env python3
"""Read-only StarCraft UMS map analysis. CHK needs only the standard library."""

import argparse
import bz2
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import re
import struct
import sys
import zlib

VERSION = "0.2.1"
CONTROLLERS = {0: "Inactive", 1: "Computer (game)", 2: "Occupied human",
               3: "Rescuable", 4: "Unused computer", 5: "Computer", 6: "Human",
               7: "Neutral", 8: "Closed", 9: "Observer"}
RACES = {0: "Zerg", 1: "Terran", 2: "Protoss", 3: "Independent", 4: "Unused",
         5: "User selectable", 6: "Random", 7: "Inactive"}
GROUPS = {12: "None", 13: "Current Player", 14: "Foes", 15: "Allies",
          16: "Neutral Players", 17: "All Players", 18: "Force 1", 19: "Force 2",
          20: "Force 3", 21: "Force 4", 26: "Non Allied Victory Players"}
BRIEFING_ACTIONS = {1: "Wait", 2: "Play WAV", 3: "Text Message",
                    4: "Mission Objectives", 5: "Show Portrait", 6: "Hide Portrait",
                    7: "Display Speaking Portrait", 8: "Transmission",
                    9: "Skip Tutorial Enabled"}


def clean_text(text):
    # Remove game formatting and terminal control characters; preserve line breaks.
    return re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]", "", text).replace("\r\n", "\n")


class MapReader:
    def __init__(self, data, encoding="auto"):
        self.sections = defaultdict(list)
        self.warnings = []
        self.complete = True
        self.encoding = encoding
        offset, visited = 0, set()
        while offset < len(data):
            if offset in visited or offset < 0 or offset + 8 > len(data):
                self.warn(f"Invalid or cyclic CHK section header at byte {offset}.")
                self.complete = False
                break
            visited.add(offset)
            name, size = struct.unpack_from("<4si", data, offset)
            end = offset + 8 + size
            if not 0 <= end <= len(data):
                self.warn(f"Section {name!r} at {offset} extends outside the file.")
                self.complete = False
                break
            if size < 0:
                self.warn(f"Signed section jump at byte {offset}; protected layout is uncertain.")
                self.complete = False
            else:
                self.sections[name].append((offset + 8, data[offset + 8:end]))
            offset = end
        self.version = self.fixed(b"VER ", 2)
        self.version = struct.unpack("<H", self.version)[0] if self.version else None
        self.string_section = b"STR "
        if self.version in (64, 206) and any(len(b) >= 4 for _, b in self.sections[b"STRx"]):
            self.string_section = b"STRx"
        width = 4 if self.string_section == b"STRx" else 2
        copies = [b for _, b in self.sections[self.string_section] if len(b) >= width]
        self.string_data = copies[-1] if copies else b""
        self.string_width = width

    def warn(self, message):
        if message not in self.warnings:
            self.warnings.append(message)

    def fixed(self, name, size):
        copies = self.sections[name]
        if not copies:
            return None
        if any(len(b) != size for _, b in copies):
            self.warn(f"{name.decode().strip()} has an invalid size; expected {size} bytes.")
            return None
        return copies[-1][1]

    def string(self, index):
        result = {"string_id": index, "text": "", "raw_text": "", "valid": True}
        if index == 0:
            return result
        b, w = self.string_data, self.string_width
        fmt = "<I" if w == 4 else "<H"
        reason = None
        if len(b) < w or index > struct.unpack_from(fmt, b)[0] or (index + 1) * w > len(b):
            reason = "missing string or offset-table entry"
        else:
            offset = struct.unpack_from(fmt, b, index * w)[0]
            end = b.find(b"\0", offset)
            if offset >= len(b) or end < 0:
                reason = "offset outside the table or missing terminator"
            else:
                raw = b[offset:end]
                encodings = [self.encoding] if self.encoding != "auto" else ["utf-8", "cp1252"]
                for encoding in encodings:
                    try:
                        text = raw.decode(encoding)
                        break
                    except UnicodeDecodeError:
                        text = None
                if text is None:
                    text = raw.decode(encodings[-1], errors="replace")
                    self.warn(f"String {index} contains undecodable bytes; use --encoding if needed.")
                result.update(text=clean_text(text), raw_text=text)
        if reason:
            result["valid"] = False
            self.warn(f"String {index}: {reason} in {self.string_section.decode().strip()}.")
        return result

    def records(self, name, optional=False):
        copies = self.sections[name]
        complete = self.complete and (bool(copies) or optional)
        if not copies and not optional:
            self.warn(f"Missing {name.decode()} section; check is uncertain.")
        records = []
        for start, b in copies:
            if len(b) % 2400:
                complete = False
                self.warn(f"{name.decode()} has a partial 2400-byte record.")
            for off in range(0, len(b) - 2399, 2400):
                raw = b[off:off + 2400]
                conditions, actions = [], []
                for i in range(16):
                    c = raw[i * 20:(i + 1) * 20]
                    if not c[15]:
                        break
                    conditions.append({"slot": i + 1, "type": c[15],
                                       "disabled": bool(c[17] & 2), "raw_hex": c.hex()})
                for i in range(64):
                    a = raw[320 + i * 32:352 + i * 32]
                    if not a[26]:
                        break
                    actions.append({"slot": i + 1, "type": a[26],
                                    "disabled": bool(a[28] & 2),
                                    "string_id": struct.unpack_from("<I", a, 4)[0],
                                    "sound_id": struct.unpack_from("<I", a, 8)[0],
                                    "time_ms": struct.unpack_from("<I", a, 12)[0],
                                    "player_or_portrait": struct.unpack_from("<I", a, 16)[0],
                                    "amount": struct.unpack_from("<I", a, 20)[0],
                                    "unit_type": struct.unpack_from("<H", a, 24)[0],
                                    "modifier": a[27], "raw_hex": a.hex()})
                selectors = [i for i in range(27) if raw[2372 + i]]
                flags = struct.unpack_from("<I", raw, 2368)[0]
                records.append({"record": len(records) + 1, "chk_offset": start + off,
                                "flags": flags, "disabled": bool(flags & 8),
                                "owner_selectors": selectors,
                                "owners": [f"Player {i + 1}" if i < 12 else GROUPS.get(i, f"Unused {i}") for i in selectors],
                                "conditions": conditions, "actions": actions})
        return records, complete


def player_settings(reader):
    owners = reader.fixed(b"OWNR", 12)
    sides = reader.fixed(b"SIDE", 12)
    if owners is None:
        reader.warn("OWNR is missing or invalid; player capacity and trigger ownership are uncertain.")
    forces = reader.sections[b"FORC"]
    force_data = forces[-1][1].ljust(20, b"\0") if forces and all(len(b) <= 20 for _, b in forces) else None
    if not forces:
        reader.warn("Missing FORC section; force settings and visible lobby capacity are uncertain.")
    if forces and force_data is None:
        reader.warn("FORC exceeds 20 bytes; force settings are uncertain.")
    slots = []
    for i in range(12):
        code = owners[i] if owners else None
        slots.append({"player": i + 1, "controller_code": code,
                      "controller": CONTROLLERS.get(code, "Unknown"),
                      "race": RACES.get(sides[i], f"Unknown ({sides[i]})") if sides else None,
                      "force": force_data[i] + 1 if force_data and i < 8 else None,
                      "lobby_seat": i < 8})
    human = [s["player"] for s in slots[:8] if s["controller_code"] in (2, 6)]
    computer = [s["player"] for s in slots[:8] if s["controller_code"] in (1, 5)]
    unknown = owners is None or any(s["controller_code"] not in CONTROLLERS for s in slots[:8])
    hidden = [p for p in human if force_data and force_data[p - 1] > 3]
    if hidden:
        reader.warn(f"Human slots {hidden} have nonstandard force IDs and may be hidden in the lobby.")
    players = {"status": "uncertain" if unknown or not reader.complete else "present",
               "configured_human_slots": len(human) if owners else None,
               "human_players": human, "computer_players": computer,
               "max_lobby_humans": len(human) - len(hidden) if not unknown and force_data and reader.complete else None,
               "slots": slots, "evidence": "OWNR (runtime settings); SIDE; FORC. Players 1–8 only count as lobby seats."}
    rows = []
    if force_data:
        for i in range(4):
            text = reader.string(struct.unpack_from("<H", force_data, 8 + i * 2)[0])
            flags = force_data[16 + i]
            members = [p + 1 for p in range(8) if force_data[p] == i]
            rows.append({"force": i + 1, "name": text["text"] if text["string_id"] else f"Force {i + 1}",
                         "name_string": text, "assigned_slots": members,
                         "human_players": [p for p in members if p in human],
                         "computer_players": [p for p in members if p in computer],
                         "initial_same_force_relationship": ("allies" if flags & 2 else "enemies (FFA within force)") if reader.complete else "uncertain",
                         "flags": flags, "random_start": bool(flags & 1), "allied": bool(flags & 2),
                         "allied_victory": bool(flags & 4), "shared_vision": bool(flags & 8)})
    invalid_force = force_data is None or any(x > 3 for x in force_data[:8])
    force_report = {"status": "uncertain" if invalid_force or not reader.complete or any(not f["name_string"]["valid"] for f in rows) else "present",
                    "forces": rows, "evidence": "FORC: stored initial force assignments and flags; alliances may change during play."}
    return players, force_report


def annotate_record(record, players, briefing=False):
    possible = set()
    unresolved = False
    for selector in record["owner_selectors"]:
        if selector < 8:
            possible.add(selector + 1)
        elif selector == 17:
            possible.update(range(1, 9))
        elif 18 <= selector <= 21:
            if any(s["force"] is None for s in players["slots"][:8]):
                unresolved = True
            possible.update(s["player"] for s in players["slots"][:8] if s["force"] == selector - 17)
        elif selector not in (8, 9, 10, 11, 12, 22, 23, 24, 25):
            unresolved = True
    known = all(s["controller_code"] is not None for s in players["slots"][:8])
    record["possible_players"] = sorted(p for p in possible if not known or players["slots"][p - 1]["controller_code"] in (1, 2, 3, 5, 6, 7))
    record["ownership_resolved"] = known and not unresolved and players["status"] == "present"
    types = [c["type"] for c in record["conditions"] if not c["disabled"]]
    record["condition_state"] = ("briefing" if record["conditions"] and record["conditions"][0]["type"] == 13 else "invalid briefing") if briefing else ("never" if 23 in types else "always" if all(t == 22 for t in types) else "conditional")
    if record["flags"] & 1:
        record["condition_state"] = "runtime state; uncertain"
    record["enabled_configuration"] = not record["disabled"] and record["condition_state"] not in ("never", "invalid briefing") and (bool(record["possible_players"]) or unresolved)


def hyper_triggers(records, complete):
    evidence = []
    unsupported = False
    for r in records:
        active = [a for a in r["actions"] if not a["disabled"]]
        waits = [a["time_ms"] for a in active if a["type"] == 4]
        short = sum(t <= 42 for t in waits)
        preserved = bool(r["flags"] & 4) or any(a["type"] == 3 for a in active)
        unsupported |= bool(r["flags"] & 1) or any(a["type"] > 59 for a in active) or any(c["type"] > 23 for c in r["conditions"] if not c["disabled"])
        if not preserved:
            continue
        if sum(t <= 126 for t in waits) < 4:
            continue
        classic = short >= 60 and all(a["type"] in (3, 4, 47) for a in active) and len(waits) == short and preserved
        eligible = r["enabled_configuration"]
        classification = "classic" if classic and eligible and r["condition_state"] == "always" and r["ownership_resolved"] and not r["flags"] & 1 else "candidate" if eligible else "inactive"
        evidence.append({k: r[k] for k in ("record", "chk_offset", "owners", "possible_players", "conditions", "condition_state", "flags", "ownership_resolved")})
        evidence[-1].update(classification=classification, short_wait_count=short,
                            waits_ms=dict(Counter(waits)), preserved=preserved)
    status = "present" if any(e["classification"] == "classic" for e in evidence) else "uncertain" if not complete or unsupported or any(e["classification"] == "candidate" for e in evidence) else "absent"
    return {"status": status, "scope": "Classic repeated-short-Wait hyper-trigger patterns; static analysis only.",
            "evidence": evidence, "runtime_verified": False,
            "limitation": "Conditional/shortened patterns are candidates. EUD acceleration and switch-based hypers are not classified; absence applies only to this detector."}


def alliance_changes(records, complete):
    evidence = []
    for r in records:
        for a in r["actions"]:
            if a["type"] != 57:
                continue
            evidence.append({k: r[k] for k in ("record", "chk_offset", "owners", "possible_players", "conditions", "condition_state")})
            evidence[-1].update(action_slot=a["slot"], target_selector=a["player_or_portrait"],
                                alliance_status_code=a["unit_type"],
                                enabled_configuration=r["enabled_configuration"] and not a["disabled"])
    return {"status": "present" if any(e["enabled_configuration"] for e in evidence) else "absent" if complete else "uncertain",
            "evidence": evidence,
            "scope": "Stored Set Alliance Status actions only; does not simulate execution, manual diplomacy, AI or EUD changes."}


def text_entries(reader, records, codes, section):
    entries = []
    for r in records:
        for a in r["actions"]:
            if a["type"] not in codes:
                continue
            entry = {k: r[k] for k in ("record", "chk_offset", "owners", "possible_players", "conditions", "condition_state", "ownership_resolved")}
            entry.update(section=section, action_slot=a["slot"], action_type=a["type"],
                         enabled_configuration=r["enabled_configuration"] and not a["disabled"],
                         action_disabled=a["disabled"], trigger_disabled=r["disabled"],
                         time_ms=a["time_ms"], string=reader.string(a["string_id"]))
            entries.append(entry)
    return entries


def entries_status(entries, complete):
    enabled = [e for e in entries if e["enabled_configuration"]]
    if not complete or any(not e["string"]["valid"] or not e["ownership_resolved"] for e in enabled):
        return "uncertain"
    return "present" if enabled else "absent"


def analyze_chk(data, source="scenario.chk", encoding="auto"):
    reader = MapReader(data, encoding)
    if not any(reader.sections[k] for k in (b"VER ", b"OWNR", b"TRIG", b"MBRF")):
        raise ValueError("No recognizable scenario sections; provide a CHK or a supported map archive.")
    players, forces = player_settings(reader)
    triggers, trig_complete = reader.records(b"TRIG")
    briefings, brief_complete = reader.records(b"MBRF", optional=True)
    for r in triggers:
        annotate_record(r, players)
    for r in briefings:
        annotate_record(r, players, briefing=True)
    forces["alliance_changing_triggers"] = alliance_changes(triggers, trig_complete)
    briefing_text = text_entries(reader, briefings, (3, 8), "MBRF")
    briefing_objectives = text_entries(reader, briefings, (4,), "MBRF")
    game_objectives = text_entries(reader, triggers, (12,), "TRIG")
    for r in briefings:
        for a in r["actions"]:
            a["name"] = BRIEFING_ACTIONS.get(a["type"], "Unknown")
            if a["type"] in (3, 4, 8):
                a["string"] = reader.string(a["string_id"])
            if a["type"] in (2, 8):
                a["sound"] = reader.string(a["sound_id"])
    has_briefing = any(r["enabled_configuration"] and any(not a["disabled"] for a in r["actions"]) for r in briefings)
    unknown_briefing = any(a["type"] not in BRIEFING_ACTIONS for r in briefings for a in r["actions"])
    brief_status = "uncertain" if not brief_complete or unknown_briefing or any(not r["ownership_resolved"] for r in briefings) or any(not e["string"]["valid"] for e in briefing_text + briefing_objectives) else "present" if has_briefing else "absent"
    sprp = reader.fixed(b"SPRP", 4)
    title = reader.string(struct.unpack_from("<H", sprp)[0]) if sprp else None
    description = reader.string(struct.unpack_from("<H", sprp, 2)[0]) if sprp else None
    return {"analyzer_version": VERSION, "source": str(source), "chk_sha256": hashlib.sha256(data).hexdigest(),
            "map_format_version": reader.version, "title": title, "description": description,
            "section_parse_complete": reader.complete, "players": players, "forces": forces,
            "hyper_triggers": hyper_triggers(triggers, trig_complete),
            "mission_briefing": {"status": brief_status, "text": briefing_text, "records": briefings},
            "mission_objectives": {"briefing": {"status": entries_status(briefing_objectives, brief_complete), "entries": briefing_objectives},
                                   "in_game": {"status": entries_status(game_objectives, trig_complete), "entries": game_objectives}},
            "trigger_count": len(triggers), "warnings": reader.warnings,
            "limitations": ["UMS configuration, not a simulation of a particular lobby or game.",
                            "Objective text is not proof of actual victory/defeat logic or which update is shown last.",
                            "Auto text decoding uses UTF-8 then Windows-1252; use --encoding cp949 for legacy Korean maps."]}


def extract_scenario(archive):
    """Use mpyq's metadata/crypto with support for encrypted scenario sectors."""
    name = "staredit\\scenario.chk"
    entry = archive.get_hash_table_entry(name)
    if entry is None:
        raise ValueError("Archive has no staredit\\scenario.chk.")
    block = archive.block_table[entry.block_table_index]
    if not block.flags & 0x80000000 or block.size > 128 * 1024 * 1024:
        raise ValueError("Missing or oversized scenario block.")
    archive.file.seek(archive.header["offset"] + block.offset)
    payload = archive.file.read(block.archived_size)
    if len(payload) != block.archived_size:
        raise ValueError("Truncated archive block.")
    encrypted = bool(block.flags & 0x10000)
    key = archive._hash("scenario.chk", "TABLE")
    if block.flags & 0x20000:
        key = ((key + block.offset) ^ block.size) & 0xffffffff

    def decrypt(b, sector_key):
        # MPQ leaves a non-word-aligned tail unchanged; mpyq's helper omits it.
        n = len(b) // 4 * 4
        return archive._decrypt(b[:n], sector_key & 0xffffffff) + b[n:] if encrypted else b

    def decompress(b, size):
        if block.flags & 0x100 and len(b) < size:
            import dclimplode
            b = dclimplode.decompressobj().decompress(b)
        elif block.flags & 0x200 and len(b) < size:
            if b[:1] == b"\x02":
                b = zlib.decompress(b[1:])
            elif b[:1] == b"\x10":
                b = bz2.decompress(b[1:])
            elif b[:1] == b"\x08":
                import dclimplode
                b = dclimplode.decompressobj().decompress(b[1:])
            else:
                raise ValueError("Unsupported MPQ compression mask.")
        if len(b) != size:
            raise ValueError("Extracted sector size does not match the archive metadata.")
        return b

    if block.flags & 0x01000000:
        return decompress(decrypt(payload, key), block.size)
    sector_size = 512 << archive.header["sector_size_shift"]
    if not 512 <= sector_size <= 16 * 1024 * 1024:
        raise ValueError("Unsupported archive sector size.")
    count = (block.size + sector_size - 1) // sector_size
    if not block.flags & (0x200 | 0x100):
        pieces = [decrypt(payload[i * sector_size:(i + 1) * sector_size], key + i) for i in range(count)]
    else:
        table_size = 4 * (count + 1 + bool(block.flags & 0x04000000))
        table = decrypt(payload[:table_size], key - 1)
        positions = struct.unpack(f"<{len(table) // 4}I", table)
        if len(positions) < count + 1 or positions[0] < table_size or any(a > b or b > len(payload) for a, b in zip(positions, positions[1:])):
            raise ValueError("Invalid sector offsets.")
        pieces = [decompress(decrypt(payload[positions[i]:positions[i + 1]], key + i), min(sector_size, block.size - i * sector_size)) for i in range(count)]
    result = b"".join(pieces)
    if len(result) != block.size:
        raise ValueError("Extracted scenario length mismatch.")
    return result


def load_map(path):
    data = path.read_bytes()
    if path.suffix.lower() in (".scm", ".scx") or data[:3] == b"MPQ":
        try:
            import mpyq
        except ImportError as exc:
            raise ValueError("Map archives require mpyq. Use an environment with mpyq, install requirements.txt, or supply an extracted scenario.chk.") from exc
        try:
            with path.open("rb") as stream:
                archive = mpyq.MPQArchive(stream, listfile=False)
                return extract_scenario(archive)
        except Exception as exc:
            raise ValueError(f"Cannot extract map archive: {exc}. Some compression/protection schemes are unsupported; supply an extracted CHK.") from exc
    return data


def markdown(report):
    def quoted(text):
        return "\n".join("> " + line for line in text.splitlines()) or "> (empty text)"

    title = report["title"]["text"] if report["title"] else Path(report["source"]).name
    p = report["players"]
    lines = [f"# {title}", "", f"Source: {report['source']}",
             f"CHK SHA-256: `{report['chk_sha256']}`", "",
             f"Configured human slots: **{p['configured_human_slots']}**; maximum visible lobby humans: **{p['max_lobby_humans']}** ({p['status']}).",
             "", "| Slot | Controller | Race | Force |", "| --- | --- | --- | --- |"]
    lines += [f"| P{s['player']} | {s['controller']} | {s['race']} | {s['force']} |" for s in p["slots"][:8]]
    lines += ["", f"## Forces ({report['forces']['status']})", ""]
    for f in report["forces"]["forces"]:
        settings = ", ".join(k.replace("_", " ") for k in ("random_start", "allied", "allied_victory", "shared_vision") if f[k]) or "none"
        lines.append(f"- Force {f['force']}: {f['name']}; initial relationship within force: **{f['initial_same_force_relationship']}**; assigned slots {f['assigned_slots']}; humans {f['human_players']}; computers {f['computer_players']}; settings: {settings}.")
    changes = report["forces"]["alliance_changing_triggers"]
    lines += ["", f"Alliance-changing triggers: **{changes['status']}**. {changes['scope']}"]
    for e in changes["evidence"]:
        if e["enabled_configuration"]:
            lines.append(f"- TRIG #{e['record']}, action {e['action_slot']}; owners {', '.join(e['owners'])}; conditions {e['condition_state']}; target selector {e['target_selector']}, alliance status code {e['alliance_status_code']}.")
    h = report["hyper_triggers"]
    lines += ["", f"## Hyper triggers: {h['status']}", "", h["scope"]]
    for e in h["evidence"]:
        lines.append(f"- TRIG #{e['record']}: {e['classification']}; {e['short_wait_count']} short waits, preserved={e['preserved']}; owners {', '.join(e['owners'])}; conditions {e['condition_state']}.")
    lines += ["", h["limitation"], "", f"## Mission briefing ({report['mission_briefing']['status']})", ""]
    for entry in report["mission_briefing"]["text"]:
        lines += [f"MBRF #{entry['record']}, action {entry['action_slot']}; owners {', '.join(entry['owners'])}; enabled={entry['enabled_configuration']}:", "", quoted(entry["string"]["text"]), ""]
    if not report["mission_briefing"]["text"]:
        lines.append("No briefing text extracted; non-text actions are included in JSON.")
    for key, label in (("briefing", "Briefing objectives"), ("in_game", "In-game objectives")):
        objectives = report["mission_objectives"][key]
        lines += ["", f"## {label} ({objectives['status']})", ""]
        for e in objectives["entries"]:
            lines += [f"{e['section']} #{e['record']}, action {e['action_slot']}; owners {', '.join(e['owners'])}; conditions {e['condition_state']}; enabled={e['enabled_configuration']}:", "", quoted(e["string"]["text"]), ""]
        if not objectives["entries"]:
            lines.append("No objective-setting actions extracted.")
    lines += ["", "## Limitations", ""] + [f"- {s}" for s in report["limitations"]]
    if report["warnings"]:
        lines += ["", "## Parse warnings", ""] + [f"- {s}" for s in report["warnings"]]
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("map", type=Path)
    parser.add_argument("--format", choices=("json", "markdown"), default="markdown")
    parser.add_argument("--encoding", default="auto", help="auto: UTF-8 then cp1252; use cp949 for legacy Korean")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    try:
        if args.output and args.output.resolve() == args.map.resolve():
            raise ValueError("Output must not overwrite the input map.")
        report = analyze_chk(load_map(args.map), args.map.resolve(), args.encoding)
        text = json.dumps(report, ensure_ascii=False, indent=2) + "\n" if args.format == "json" else markdown(report)
        if args.output:
            args.output.write_text(text, encoding="utf-8")
        else:
            print(text, end="")
        return 0
    except (OSError, ValueError, LookupError) as exc:
        print(f"Analysis failed: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
