"""Compare Temple Siege revisions using archived StarCraft CHK files."""

import argparse
import json
import struct
from collections import Counter, defaultdict
from dataclasses import dataclass
from datetime import datetime, timezone
from itertools import combinations
from pathlib import Path

import requests

RELEASE = datetime(1998, 3, 31, tzinfo=timezone.utc).timestamp()
ARCHIVE = "https://scmscx.com"
MAPS = {
    "V57b4g6D": "v1",
    "zyVrjf2k": "v1.2",
    "ycqfptDt": "v1.4M",
    "ts8k5R4t": "v1.4MT",
    "fDztfYcs": "v1.5 Beta",
    "G84k8kdp": "v1.4M3",
    "gTf72pyx": "v1.4",
    "gVR5tYV2": "v1.5 b",
    "TGsHDqrk": "v1.4M6",
    "szs33H56": "v1.5 d4",
    "4Yqx9qpy": "v1.4M7",
    "HYsjjTgz": "v1.4M3.4",
    "dDBVq8pz": "M8e",
    "fb4gsphg": "M8T",
    "6sd4chqs": "v1.6 beta p",
    "xB2f6kT4": "M9d",
    "hVxDRtss": "v1.4M2",
    "qhrcbtfc": "M9T",
    "hkq5hc6V": "M9e",
    "gRkHrrTr": "C1f",
}
# TRIG action IDs for Play WAV, Display Text, Set Mission Objectives and Comment.
PRESENTATION_ACTIONS = {8, 9, 12, 47}
# Leaderboard actions use a string-table ID for their display label.
LEADERBOARD_ACTIONS = {17, 18, 19, 20, 21, 33, 34, 35, 36, 37}
TRIGGER_SIZE = 2400
ACTION_OFFSET = 320
TRAILER_OFFSET = 2368


@dataclass
class Scenario:
    map_id: str
    first_recorded: str
    dimensions: tuple[int, int]
    tileset: int
    tiles: tuple[int, ...]
    units: Counter
    raw_triggers: Counter
    gameplay_triggers: Counter
    irregular_tail: bool


def get(session, path):
    response = session.get(f"{ARCHIVE}{path}", timeout=35)
    response.raise_for_status()
    return response


def get_inputs(session, map_id, input_dir):
    if input_dir:
        timestamps = json.loads((input_dir / f"{map_id}.timestamps.json").read_bytes())
        return timestamps, (input_dir / f"{map_id}.chk").read_bytes()
    timestamps = get(session, f"/api/uiv2/timestamps/{map_id}").json()
    metadata = get(session, f"/api/uiv2/map_info/{map_id}").json()
    chk = get(session, f"/api/chk/{metadata['meta']['chkhash']}").content
    return timestamps, chk


def read_sections(chk):
    sections = defaultdict(list)
    offset = 0
    visited = set()
    while offset + 8 <= len(chk):
        if offset in visited:
            raise ValueError("Cyclic CHK section chain")
        visited.add(offset)
        name, size = struct.unpack_from("<4si", chk, offset)
        start = offset + 8
        offset = start + size
        if not 0 <= offset <= len(chk):
            return sections, True
        if size >= 0:
            sections[name].append(chk[start:offset])
    return sections, offset != len(chk)


def read_terrain(sections, dimensions):
    size = dimensions[0] * dimensions[1] * 2
    terrain = bytearray()
    for chunk in sections[b"MTXM"]:
        # Repeated MTXM sections overwrite the prefix of the existing tile grid.
        if len(chunk) % 2:
            raise ValueError("Incomplete MTXM tile")
        terrain[:len(chunk)] = chunk
    if len(terrain) < size:
        raise ValueError("Incomplete MTXM grid")
    return tuple(tile for (tile,) in struct.iter_unpack("<H", terrain[:size]))


def records(sections, name, size):
    chunks = sections[name]
    if not chunks or any(len(chunk) % size for chunk in chunks):
        raise ValueError(f"Missing or incomplete {name.decode()} section")
    return (
        chunk[offset:offset + size]
        for chunk in chunks
        for offset in range(0, len(chunk), size)
    )


def read_placements(sections):
    # Position, unit type, and owner are stable across editor serial renumbering.
    return Counter(
        (*struct.unpack_from("<HHH", unit, 4), unit[16])
        for unit in records(sections, b"UNIT", 36)
    )


def gameplay_signature(trigger):
    conditions = tuple(
        trigger[offset:offset + 20]
        for offset in range(0, ACTION_OFFSET, 20)
        if trigger[offset + 15]
    )
    actions = []
    for offset in range(ACTION_OFFSET, TRAILER_OFFSET, 32):
        action = trigger[offset:offset + 32]
        opcode = action[26]
        if opcode == 0 or opcode in PRESENTATION_ACTIONS:
            continue
        if opcode in LEADERBOARD_ACTIONS:
            action = action[:4] + bytes(4) + action[8:]
        actions.append(action)
    if actions:
        # Preserve condition/action order, location IDs, flags, and player masks.
        # Across records, use a multiset so a trigger moved in the list can match.
        return conditions, tuple(actions), trigger[TRAILER_OFFSET:2399]
    return None


def load_scenario(session, map_id, input_dir):
    timestamps, chk = get_inputs(session, map_id, input_dir)
    earliest = min((value for value in timestamps if value >= RELEASE), default=None)
    first_recorded = (
        datetime.fromtimestamp(earliest, timezone.utc).date().isoformat()
        if earliest is not None else "unknown"
    )
    sections, irregular_tail = read_sections(chk)
    if not sections[b"DIM "] or not sections[b"ERA "]:
        raise ValueError(f"{map_id}: missing DIM or ERA")
    dimensions = struct.unpack("<HH", sections[b"DIM "][-1])
    tileset, = struct.unpack("<H", sections[b"ERA "][-1])
    raw_triggers = Counter(records(sections, b"TRIG", TRIGGER_SIZE))
    gameplay_triggers = Counter()
    for trigger, count in raw_triggers.items():
        signature = gameplay_signature(trigger)
        if signature is not None:
            gameplay_triggers[signature] += count
    return Scenario(
        map_id, first_recorded, dimensions, tileset & 7,
        read_terrain(sections, dimensions), read_placements(sections),
        raw_triggers, gameplay_triggers, irregular_tail,
    )


def shared(left, right):
    return sum(min(count, right[item]) for item, count in left.items() if item in right)


def compare(left, right):
    tiles = ""
    if left.dimensions == right.dimensions and left.tileset == right.tileset:
        tiles = sum(a == b for a, b in zip(left.tiles, right.tiles))
    placements = shared(left.units, right.units)
    exact = shared(left.raw_triggers, right.raw_triggers)
    gameplay = shared(left.gameplay_triggers, right.gameplay_triggers)
    combined = left.gameplay_triggers.total() + right.gameplay_triggers.total() - gameplay
    return tiles, placements, exact, gameplay, gameplay / combined if combined else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input-dir", type=Path, help="Use saved <map_id>.chk and .timestamps.json files.",
    )
    args = parser.parse_args()
    with requests.Session() as session:
        scenarios = [load_scenario(session, map_id, args.input_dir) for map_id in MAPS]
    scenarios.sort(key=lambda scenario: (scenario.first_recorded, scenario.map_id))
    print("ID\tVersion\tEarliest recorded (UTC)\tGrid\tUnits\tTRIG\tGameplay\tIrregular tail")
    for scenario in scenarios:
        width, height = scenario.dimensions
        print(
            f"{scenario.map_id}\t{MAPS[scenario.map_id]}\t{scenario.first_recorded}\t"
            f"{width}x{height}\t{scenario.units.total()}\t{scenario.raw_triggers.total()}\t"
            f"{scenario.gameplay_triggers.total()}\t{scenario.irregular_tail}"
        )
    print("\nLeft ID\tRight ID\tTiles\tPlacements\tExact TRIG\tShared gameplay\tGameplay Jaccard")
    for left, right in combinations(scenarios, 2):
        tiles, placements, exact, gameplay, similarity = compare(left, right)
        print(
            f"{left.map_id}\t{right.map_id}\t{tiles}\t{placements}\t"
            f"{exact}\t{gameplay}\t{similarity:.4f}"
        )

if __name__ == "__main__":
    main()
