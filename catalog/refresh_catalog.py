"""Publish a compact catalog of stations and lines in service on the chosen day."""
import argparse
import gzip
import json
import re
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo

from station_catalog import build_catalog

WL_URL = 'https://www.wienerlinien.at/ogd_realtime/doku/ogd/wienerlinien-ogd-'
RAIL_URL = 'https://fahrplan.oebb.at/bin/mgate.exe'
DIRECTORY = Path(__file__).resolve().parent
RAIL_LINE = re.compile(r'S\d{1,2}')


def download(url, payload=None):
    if payload is None:
        request = Request(url)
    else:
        request = Request(url, json.dumps(payload).encode(),
                          {'Content-Type': 'application/json'})
    with urlopen(request, timeout=30) as response:
        return response.read()


def rail_board(stop, day, clock):
    return {'meth': 'StationBoard', 'req': {
        'type': 'DEP', 'date': day, 'time': clock, 'maxJny': 45,
        'stbLoc': {'type': 'S', 'extId': str(stop)},
        'jnyFltrL': [{'type': 'PROD', 'mode': 'INC', 'value': '32'}],
    }}


def rail_routes(stops, day):
    stops = list(stops.items())

    def batch(entries):
        result = defaultdict(set)
        for clock in ('070000', '133000', '190000'):
            payload = {
                'ver': '1.45', 'lang': 'de',
                'client': {'type': 'IPH', 'id': 'OEBB', 'v': '6030600', 'name': 'oebbPROD-ADHOC'},
                'auth': {'type': 'AID', 'aid': 'OWDL4fE4ixNiPBBm'},
                'svcReqL': [rail_board(stop, day, clock) for _, stop in entries],
            }
            services = json.loads(download(RAIL_URL, payload))['svcResL']
            for (name, stop), service in zip(entries, services, strict=True):
                if service.get('err') != 'OK':
                    raise ValueError(f'ÖBB-Abfrage für {name}: {service.get("err")}')
                board = service['res']
                for journey in board.get('jnyL', []):
                    if journey.get('isCncl') or journey.get('status') == 'C' or journey.get('stbStop', {}).get('dCncl'):
                        continue
                    target = journey.get('dirTxt', '').strip()
                    product = journey.get('prodX')
                    if not target or product is None:
                        continue
                    label = board['common']['prodL'][product].get('nameS', '')
                    line = ''.join(label.split())
                    if RAIL_LINE.fullmatch(line):
                        result[name, stop].add((line, target))
        return [[name, stop, sorted(choices)] for (name, stop), choices in result.items()]

    with ThreadPoolExecutor(max_workers=3) as executor:
        batches = [stops[i:i + 4] for i in range(0, len(stops), 4)]
        return sorted(row for rows in executor.map(batch, batches) for row in rows)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('output', type=Path)
    parser.add_argument('--day', default=(datetime.now(ZoneInfo('Europe/Vienna')).date() +
                                          timedelta(days=1)).strftime('%Y%m%d'))
    parser.add_argument('--local-csv', type=Path)
    parser.add_argument('--rail-file', type=Path)
    args = parser.parse_args()
    with TemporaryDirectory() as temporary:
        directory = args.local_csv or Path(temporary)
        if args.local_csv is None:
            for name in ('haltestellen', 'haltepunkte', 'linien', 'fahrwegverlaeufe'):
                (directory / f'{name}.csv').write_bytes(download(f'{WL_URL}{name}.csv'))
        rail = (json.loads(args.rail_file.read_text()) if args.rail_file else
                rail_routes(json.loads((DIRECTORY / 'sbahn_stops.json').read_text()), args.day))
        catalog = build_catalog(directory, rail)
    if len(rail) < 20 or len(catalog['stations']) < 500 or len(catalog['routes']) < 500:
        raise ValueError('Unvollständiger Katalog')
    compressed = gzip.compress(json.dumps(catalog, ensure_ascii=False, separators=(',', ':'),
                                          sort_keys=True).encode(), mtime=0)
    if len(compressed) > 384 * 1024:
        raise ValueError(f'Katalog ist zu groß: {len(compressed)} Bytes')
    args.output.write_bytes(compressed)
    print(f'{len(catalog["stations"])} Stationen, {len(rail)} S-Bahn-Stationen, {len(compressed)} Bytes')


if __name__ == '__main__':
    main()
