"""Pack Wiener Linien GTFS service calendars and shared trip patterns."""
import csv
import io
from tempfile import TemporaryDirectory
import zipfile
from collections import defaultdict
from datetime import datetime, timedelta
from pathlib import Path
from struct import pack
from urllib.request import urlretrieve

URL = 'https://www.wienerlinien.at/ogd_realtime/doku/ogd/gtfs/gtfs.zip'


def date(value):
    return datetime.strptime(value, '%Y%m%d').date()


def build(directory, source, output):
    def local(name):
        with (directory / (name+'.csv')).open(encoding='utf-8-sig') as f:
            yield from csv.DictReader(f, delimiter=';')

    archive = zipfile.ZipFile(source)
    def feed(name):
        with archive.open(name+'.txt') as f:
            yield from csv.reader(io.TextIOWrapper(f, encoding='utf-8-sig'))

    def records(name):
        rows = feed(name)
        next(rows)
        return rows

    calendar = list(records('calendar'))
    changes = list(records('calendar_dates'))
    start = min(date(r[-2]) for r in calendar)
    end = max(date(r[-1]) for r in calendar)
    days = (end-start).days+1
    masks = defaultdict(int)
    for service,*week,first,last in calendar:
        for i in range((date(first)-start).days,(date(last)-start).days+1):
            if week[(start.weekday()+i)%7]=='1':
                masks[service] |= 1<<i
    for service,day,kind in changes:
        i = (date(day)-start).days
        if 0<=i<days:
            if kind=='1':
                masks[service] |= 1<<i
            else:
                masks[service] &= ~(1<<i)
    lines = {r['LineID']:r['LineText'] for r in local('linien')}
    points = {r['StopID']:int(r['DIVA'])%100000 for r in local('haltepunkte') if r['DIVA'].isdigit()}
    platforms = defaultdict(set)
    for r in local('fahrwegverlaeufe'):
        stop = r['StopID']
        if stop in points and r['LineID'] in lines and r['Direction']:
            platforms[lines[r['LineID']],int(r['Direction']),points[stop]].add(int(stop))
    routes = {r[0]:('LB' if '-WLB-' in r[0] else r[2]) for r in records('routes')}
    trips = {t:(routes[r],int(d)+1,s,h.removeprefix('Wien ')) for r,s,t,_,h,d,*_ in records('trips') if d in ('0','1') and masks[s]}
    patterns = defaultdict(list)
    paths = defaultdict(list)
    for trip,_,clock,stop,seq,pickup,*_ in records('stop_times'):
        if trip not in trips or pickup=='1':
            continue
        line,direction,_,_=trips[trip]
        key=(line,direction,int(stop.split(':')[2]))
        if key in platforms:
            h,m,s=map(int,clock.split(':'))
            paths[trip].append((h*3600+m*60+s,key))
    for trip,path in paths.items():
        line,direction,service,target=trips[trip]
        first=path[0][0]
        offsets=tuple((stop,seconds-first) for seconds,key in path for stop in sorted(platforms[key]))
        patterns[line,direction,service,target,offsets].append(first)
    services=sorted(masks)
    indices={s:i for i,s in enumerate(services)}
    data=bytearray(pack('<4sIHH',b'WLT1',(start-date('19700101')).days,days,len(services)))
    for service in services:
        data.extend(masks[service].to_bytes((days+7)//8,'little'))
    path_offsets={}
    for (line,direction,service,target,path),times in sorted(patterns.items()):
        if path not in path_offsets:
            data.extend(pack('<BH',0,len(path)))
            path_offsets[path]=len(data)
            for stop,offset in path:
                data.extend(pack('<Hi',stop,offset))
        name=line.encode()
        head=target.encode()
        data.extend(pack('<BBHBIH',len(name),direction,indices[service],len(head),path_offsets[path],len(times)))
        data.extend(name+head)
        data.extend(pack('<'+'I'*len(times),*sorted(times)))
    if not 100000<len(data)<=3500000:
        raise ValueError(len(data))
    output.write_bytes(data)
    print(start,end,len(patterns),len(data))


if __name__=='__main__':
    from refresh_catalog import WL_URL, download
    with TemporaryDirectory() as tmp:
        folder = Path(tmp)
        for name in ('haltepunkte','linien','fahrwegverlaeufe'):
            (folder/(name+'.csv')).write_bytes(download(WL_URL+name+'.csv'))
        urlretrieve(URL,folder/'gtfs.zip')
        build(folder,folder/'gtfs.zip',Path(__file__).with_suffix('.bin'))
