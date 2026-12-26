"""Build the same catalog for the firmware fallback and the daily download."""
import csv
from collections import defaultdict


def build_catalog(directory, rail):
    def rows(name):
        with open(directory/(name+'.csv'),encoding='utf-8-sig') as f:
            yield from csv.DictReader(f,delimiter=';')

    stops=[r for r in rows('haltestellen') if '(AST)' not in r['PlatformText'].upper()]
    names={r['DIVA']:r['PlatformText'] for r in stops}
    catalog=sorted([[r['PlatformText'],r['DIVA'],r['Municipality']] for r in stops])
    if len(catalog) != len(names) or not all(r[1].isdigit() for r in catalog):
        raise ValueError('Ungültige Wiener-Linien-Stationsdaten')
    # Earlier pattern numbers describe the regular route. Later patterns include short turns.
    points={r['StopID']:r for r in rows('haltepunkte')}
    lines={r['LineID']:r['LineText'] for r in rows('linien')}
    patterns=defaultdict(list)
    for r in rows('fahrwegverlaeufe'):
        if r['Direction'] and r['StopID'] in points and r['LineID'] in lines:
            patterns[(r['LineID'],r['Direction'],int(r['PatternID']))].append((int(r['StopSeqCount']),r['StopID']))

    endpoints={}
    station_routes=defaultdict(dict)
    for (line,direction,pattern),path in sorted(patterns.items()):
        path.sort()
        end=points[path[-1][1]]
        target=names.get(end['DIVA']) or end['StopText']
        if '(AST)' in target.upper():continue
        for _,stop in path[:-1]:
            key=stop+'|'+lines[line]+'|'+direction
            diva=points[stop]['DIVA']
            direction_key=(lines[line],direction)
            if diva in names:
                station_routes[diva].setdefault(direction_key,[lines[line],target,int(stop),direction,key])
            targets=endpoints.setdefault(key,[])
            if target not in targets:
                targets.append(target)

    # The live monitor also reports this scheduled U1 short turn.
    for key,targets in endpoints.items():
        if key.endswith('|U1|2') and targets[0]=='Oberlaa' and 'Alaudagasse' not in targets:
            targets.append('Alaudagasse')
    points_by_station=defaultdict(list)
    for stop,info in points.items():
        points_by_station[info['DIVA']].append(stop)
    routes={}
    for diva,choices in station_routes.items():
        routes[diva]=[]
        for line,target,stop,direction,key in choices.values():
            alternatives=list(endpoints[key])
            for point in points_by_station[diva]:
                if point==str(stop):continue
                for other in endpoints.get(point+'|'+line+'|'+direction,[]):
                    if other not in alternatives:alternatives.append(other)
            routes[diva].append([line,target,stop,direction,alternatives])
    # ÖBB SCOTTY station boards supply their own station IDs and exact destination
    # labels. Keep them separate from Wiener Linien DIVA and platform numbers.
    for name, stop, choices in rail:
        station_key=f'oebb:{stop}'
        catalog.append([f'{name} (S-Bahn)',station_key,'ÖBB'])
        routes[station_key]=[]
        for line,target in choices:
            direction=f'oebb:{target}'
            routes[station_key].append([line,target,stop,direction,[target]])
            endpoints[f'{stop}|{line}|{direction}']=[target]
    catalog.sort()
    return dict(version=1, stations=catalog, routes=routes, endpoints=endpoints)
