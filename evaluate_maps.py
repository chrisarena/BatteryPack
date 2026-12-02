import requests

from datetime import datetime
from pathlib import Path

SEARCH_TERMS = ""
IGNORE_TERMS = ""
BEST_VERSIONS = 25
LOG_FILE = Path(__file__).with_name("fetch_logs.md")

class ClassicMapFile:
    examined_scmscx_ids = set()

    def __init__(self, map_data):
        self.is_match = False
        self.first_seen = None
        self.scmscx_id = map_data['id']
        self.name = self.select_filename()
        self.score = self.check_timestamps()

    def __str__(self):
        earliest_date = datetime.fromtimestamp(self.first_seen).strftime("%b %Y")
        base_url = 'https://scmscx.com/map/'
        nbsp = ' '
        name = self.name.ljust(33, nbsp)
        return (
            f'- [{self.scmscx_id}](<{base_url}{self.scmscx_id}>) '
            f'`({earliest_date}): {name} | {self.score} unique uploads`'
        )

    def __eq__(self, other):
        return self.scmscx_id == other.scmscx_id

    def __hash__(self):
        return hash(self.scmscx_id)

    def select_filename(self):
        if self.scmscx_id in ClassicMapFile.examined_scmscx_ids:
            return 0 # Already examined this result
        else:
            ClassicMapFile.examined_scmscx_ids.add(self.scmscx_id)
        url = f"https://scmscx.com/api/uiv2/filenames2/{self.scmscx_id}"
        filenames = requests.get(url).json()
        # pick the most common filename; skip fuzzy/ignored matches
        counts = {}
        for upload in filenames:
            name = upload['filename']
            if any(term.lower() in name.lower() for term in IGNORE_TERMS.lower().split()):
                continue # ignored
            if all(term.lower() in name.lower() for term in SEARCH_TERMS.lower().split()):
                self.is_match = True
                counts[name] = counts.get(name, 0) + 1
        return max(counts, key=counts.get, default=None)

    def check_timestamps(self):
        timestamps = requests.get(url=f"https://scmscx.com/api/uiv2/timestamps/{self.scmscx_id}").json()
        cleaned = [time for time in timestamps if time >= datetime(1998, 1, 1).timestamp()]
        self.first_seen = min(cleaned) if cleaned else 0
        if self.first_seen >= datetime(2010, 7, 27).timestamp():
            self.is_match = False # Don't bother, after SC2
        if not self.is_match:
            return 0  # Not a relevant match
        deduped = {time % 3600 for time in cleaned}  # handle time-zone duplicates
        return len(deduped)

def main():
    separator = "\n--\n\n"
    ignore_string = f", ignoring `{IGNORE_TERMS}`" if IGNORE_TERMS else ""
    print_and_log(f"{separator}Searching for `{SEARCH_TERMS.upper()}`{ignore_string}  ")
    candidates = find_candidate_links()
    ranked = sorted(candidates, key=lambda x: x.score, reverse=True)
    for top_map in ranked[:BEST_VERSIONS]:
        print_and_log(top_map)

def print_and_log(message):
    print(message)
    with LOG_FILE.open("a", encoding="utf-8") as log:
        log.write(f"{message}\n")

def find_candidate_links():
    url = f"https://scmscx.com/api/uiv2/search/{SEARCH_TERMS}"
    params = {
        "sort": "lastmodifiedold",
        "file_names": "false",
        "unit_names": "false",
        "force_names": "false",
        "scenario_descriptions": "false",
        "offset": 0,
    }
    data = requests.get(url=url, params=params).json()
    hits = data['total_results']
    print_and_log(f"Found {hits} fuzzy matches; examining each  ")

    candidates = set()
    while data['maps']:
        for link in data['maps']:
            candidate = ClassicMapFile(link)
            if candidate.is_match:
                candidates.add(candidate)
        scmscx_page_size = 300
        params['offset'] = params.get('offset') + scmscx_page_size
        if params['offset'] >= hits:
            break
        data = requests.get(url=url, params=params).json()
    print_and_log(f"{len(candidates)} candidate maps found  ")
    return candidates


if __name__ == "__main__":
    main()
