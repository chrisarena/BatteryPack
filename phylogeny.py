import requests

from datetime import datetime,   timezone

STARCRAFT_RELEASE = datetime(1998, 1, 1).timestamp()
PILOT_MAP_IDS = (
    "qDryYc2g",  # January 1999 candidate
    "DjjBcD66",  # February 1999 candidate
    "sRrdjrGq",  # V7.0
    "BxsgpdHp",  # Platinum III
    "3pzRG588",  # Gold v2.0
)

def earliest_valid_timestamp(map_id):
    timestamps = requests.get(f"https://scmscx.com/api/uiv2/timestamps/{map_id}").json()
    return min((timestamp for timestamp in timestamps if timestamp >= STARCRAFT_RELEASE), default=None)

def main():
    for map_id in PILOT_MAP_IDS:
        earliest = earliest_valid_timestamp(map_id)
        if earliest is not None:
            date = datetime.fromtimestamp(earliest, timezone.utc).date()
            print(f"{date}  https://scmscx.com/map/{map_id}")


if __name__ == "__main__":
    main()
