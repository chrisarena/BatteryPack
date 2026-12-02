"""Count SCMSCX uploads using the map pack's timestamp heuristic."""

import json
import sys
from datetime import datetime


def main():
    cutoff = datetime(1998, 1, 1).timestamp()
    try:
        timestamps = json.load(sys.stdin)
        if not isinstance(timestamps, list) or any(type(t) not in (int, float) for t in timestamps):
            raise ValueError("expected an array of numeric timestamps")
    except ValueError as error:
        sys.exit(f"Upload count unavailable: {error}")
    print(len({t % 3600 for t in timestamps if t >= cutoff}))


if __name__ == "__main__":
    main()
