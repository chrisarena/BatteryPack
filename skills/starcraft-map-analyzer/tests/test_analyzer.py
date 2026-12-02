import hashlib
import json
import os
from pathlib import Path
import struct
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from analyze_map import analyze_chk, load_map


def section(name, data):
    return name + struct.pack("<i", len(data)) + data


def string_table(values, extended=False):
    width, fmt = (4, "I") if extended else (2, "H")
    offset = width * (len(values) + 1)
    offsets, data = [], b""
    for text in values:
        raw = text.encode("utf-8") + b"\0"
        offsets.append(offset + len(data))
        data += raw
    return struct.pack("<" + fmt * (len(values) + 1), len(values), *offsets) + data


def action(code, string=0, time=0, disabled=False):
    data = bytearray(32)
    struct.pack_into("<I", data, 4, string)
    struct.pack_into("<I", data, 12, time)
    data[26], data[28] = code, 2 if disabled else 0
    return bytes(data)


def trigger(actions, conditions=(22,), flags=0, owners=(17,)):
    data = bytearray(2400)
    for i, code in enumerate(conditions):
        data[i * 20 + 15] = code
    for i, a in enumerate(actions):
        data[320 + i * 32:352 + i * 32] = a
    struct.pack_into("<I", data, 2368, flags)
    for p in owners:
        data[2372 + p] = 1
    return bytes(data)


def scenario(triggers=b"", briefing=None, extra=b"", owners=None):
    owner_data = owners or bytes([6, 5, 7, 0, 0, 0, 0, 9, 6, 6, 6, 6])
    force_data = bytes([0, 1, 1, 0, 0, 0, 0, 0]) + struct.pack("<4H", 2, 0, 0, 0) + bytes([14, 1, 0, 0])
    data = section(b"VER ", struct.pack("<H", 205)) + section(b"OWNR", owner_data)
    data += section(b"SIDE", bytes([1] * 12)) + section(b"FORC", force_data)
    data += section(b"STR ", string_table(["Map", "Team", "Briefing text", "Briefing objective", "In-game objective"]))
    data += section(b"SPRP", struct.pack("<HH", 1, 0)) + section(b"TRIG", triggers)
    if briefing is not None:
        data += section(b"MBRF", briefing)
    return data + extra


def hypers(**kwargs):
    return trigger([action(4) for _ in range(62)] + [action(3)], **kwargs)


class AnalyzerTests(unittest.TestCase):
    def test_capacity_and_force_flags(self):
        r = analyze_chk(scenario())
        self.assertEqual(r["players"]["configured_human_slots"], 1)
        self.assertEqual(r["players"]["max_lobby_humans"], 1)
        self.assertEqual(r["players"]["computer_players"], [2])
        f = r["forces"]["forces"][0]
        self.assertEqual(f["name"], "Team")
        self.assertTrue(f["allied"] and f["allied_victory"] and f["shared_vision"])
        self.assertFalse(f["random_start"])
        self.assertEqual(f["initial_same_force_relationship"], "allies")

    def test_same_force_can_be_ffa_despite_victory_and_vision(self):
        force = bytes(8) + struct.pack("<4H", 2, 0, 0, 0) + bytes([12, 0, 0, 0])
        r = analyze_chk(scenario(extra=section(b"FORC", force), owners=bytes([6, 6] + [0] * 10)))
        f = r["forces"]["forces"][0]
        self.assertEqual(f["human_players"], [1, 2])
        self.assertEqual(f["initial_same_force_relationship"], "enemies (FFA within force)")
        self.assertTrue(f["allied_victory"] and f["shared_vision"])
        self.assertFalse(f["allied"])

    def test_alliance_actions_do_not_replace_initial_relationship(self):
        for disabled, expected in ((False, "present"), (True, "absent")):
            r = analyze_chk(scenario(trigger([action(57, disabled=disabled)])))
            self.assertEqual(r["forces"]["alliance_changing_triggers"]["status"], expected)
            self.assertEqual(r["forces"]["forces"][0]["initial_same_force_relationship"], "allies")
        r = analyze_chk(scenario(trigger([action(57)], conditions=(23,))))
        self.assertEqual(r["forces"]["alliance_changing_triggers"]["status"], "absent")

    def test_classic_and_shortened_candidates(self):
        self.assertEqual(analyze_chk(scenario(hypers()))["hyper_triggers"]["status"], "present")
        short = trigger([action(4)] * 5 + [action(3)])
        self.assertEqual(analyze_chk(scenario(short))["hyper_triggers"]["status"], "uncertain")
        slow = trigger([action(4, time=60)] * 62 + [action(3)])
        self.assertEqual(analyze_chk(scenario(slow))["hyper_triggers"]["status"], "uncertain")

    def test_disabled_never_ownerless_inactive(self):
        for data in (hypers(flags=8), hypers(conditions=(23,)), hypers(owners=()), hypers(owners=(3,))):
            with self.subTest(data=data[-32:]):
                result = analyze_chk(scenario(data))["hyper_triggers"]
                self.assertEqual(result["status"], "absent")
                self.assertEqual(result["evidence"][0]["classification"], "inactive")

    def test_conditional_and_force_owners(self):
        r = analyze_chk(scenario(hypers(conditions=(15,))))
        self.assertEqual(r["hyper_triggers"]["status"], "uncertain")
        r = analyze_chk(scenario(hypers(owners=(18,))))
        self.assertEqual(r["hyper_triggers"]["evidence"][0]["possible_players"], [1])

    def test_disabled_waits_and_zero_terminator(self):
        disabled = trigger([action(4, disabled=True)] * 62 + [action(3)])
        self.assertEqual(analyze_chk(scenario(disabled))["hyper_triggers"]["status"], "absent")
        after_zero = bytearray(hypers())
        after_zero[346] = 0
        self.assertEqual(analyze_chk(scenario(bytes(after_zero)))["hyper_triggers"]["status"], "absent")

    def test_record_preserve_flag(self):
        t = trigger([action(4)] * 63, flags=4)
        self.assertEqual(analyze_chk(scenario(t))["hyper_triggers"]["status"], "present")

    def test_non_preserved_wait_sequences_are_excluded(self):
        for actions in ([action(4)] * 62, [action(4)] * 62 + [action(3, disabled=True)]):
            r = analyze_chk(scenario(trigger(actions)))["hyper_triggers"]
            self.assertEqual(r["status"], "absent")
            self.assertEqual(r["evidence"], [])

    def test_briefing_and_objectives_stay_separate(self):
        briefing = trigger([action(3, string=3), action(4, string=4)], conditions=(13,))
        gameplay = trigger([action(12, string=5)])
        r = analyze_chk(scenario(gameplay, briefing))
        self.assertEqual(r["mission_briefing"]["text"][0]["string"]["text"], "Briefing text")
        self.assertEqual(r["mission_objectives"]["briefing"]["entries"][0]["string"]["text"], "Briefing objective")
        self.assertEqual(r["mission_objectives"]["in_game"]["entries"][0]["string"]["text"], "In-game objective")
        disabled = trigger([action(12, string=5, disabled=True)])
        r = analyze_chk(scenario(disabled))
        self.assertEqual(r["mission_objectives"]["in_game"]["status"], "absent")
        self.assertFalse(r["mission_objectives"]["in_game"]["entries"][0]["enabled_configuration"])

    def test_incomplete_data_is_not_absence(self):
        for data in (scenario(extra=b"TAIL"), scenario(b"broken"), section(b"VER ", b"\xcd\0")):
            self.assertEqual(analyze_chk(data)["hyper_triggers"]["status"], "uncertain")
        partial = scenario(briefing=b"partial")
        self.assertEqual(analyze_chk(partial)["mission_briefing"]["status"], "uncertain")

    def test_unknown_string_is_not_empty_objective(self):
        r = analyze_chk(scenario(trigger([action(12, string=500)])))
        self.assertEqual(r["mission_objectives"]["in_game"]["status"], "uncertain")
        self.assertTrue(r["warnings"])

    def test_missing_briefing_is_absent(self):
        r = analyze_chk(scenario())
        self.assertEqual(r["mission_briefing"]["status"], "absent")
        self.assertEqual(r["mission_objectives"]["briefing"]["status"], "absent")

    def test_duplicate_trigger_sections_and_extended_strings(self):
        extra = section(b"TRIG", hypers())
        extra += section(b"VER ", struct.pack("<H", 206))
        extra += section(b"STRx", string_table(["Extended title"], extended=True))
        r = analyze_chk(scenario(trigger([]), extra=extra))
        self.assertEqual(r["hyper_triggers"]["evidence"][0]["record"], 2)
        self.assertEqual(r["title"]["text"], "Extended title")

    def test_cyclic_section_jump_and_unknown_opcode(self):
        cycle = scenario(extra=b"JUMP" + struct.pack("<i", -8))
        self.assertFalse(analyze_chk(cycle)["section_parse_complete"])
        r = analyze_chk(scenario(trigger([action(99)])))
        self.assertEqual(r["hyper_triggers"]["status"], "uncertain")


@unittest.skipUnless(os.environ.get("STARCRAFT_CALIBRATION_DIR"), "Set STARCRAFT_CALIBRATION_DIR for real-map checks")
class CalibrationTests(unittest.TestCase):
    def test_known_examples(self):
        fixtures = json.loads((ROOT / "references/calibration.json").read_text())
        for fixture in fixtures:
            p = Path(os.environ["STARCRAFT_CALIBRATION_DIR"]) / (fixture["map_id"] + ".chk")
            with self.subTest(map_id=fixture["map_id"]):
                data = p.read_bytes()
                self.assertEqual(hashlib.sha256(data).hexdigest(), fixture["chk_sha256"])
                self.assertEqual(analyze_chk(data)["hyper_triggers"]["status"], fixture["expected_classic_hypers"])


@unittest.skipUnless(os.environ.get("STARCRAFT_ARCHIVE_DIR"), "Set STARCRAFT_ARCHIVE_DIR for archive checks")
class ArchiveTests(unittest.TestCase):
    def test_archives_match_independent_extracted_chk(self):
        directory = Path(os.environ["STARCRAFT_ARCHIVE_DIR"])
        paths = list(directory.glob("*.scx"))
        self.assertTrue(paths, "No archive fixtures found")
        for p in paths:
            with self.subTest(map=p.name):
                self.assertEqual(load_map(p), p.with_suffix(".chk").read_bytes())


if __name__ == "__main__":
    unittest.main()
