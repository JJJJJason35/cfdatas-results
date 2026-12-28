import csv, glob, os
REGION = {'HKG':'HK-best.txt','SIN':'SG-best.txt','NRT':'JP-best.txt','KIX':'JP-best.txt','HND':'JP-best.txt'}
US = {'LAX','SJC','SEA','ORD','DFW','IAD','EWR','ATL','MIA','PHX','DEN','PDX','SLC','IAH','BOS','JFK'}
rows = []
for src in glob.glob('*.csv'):
    with open(src, newline='', encoding='utf-8-sig') as f:
        for r in csv.reader(f):
            if len(r) < 6 or r[0] == 'IP':
                continue
            ip, port, dc, area, lat, fail = [x.strip() for x in r[:6]]
            speed = r[6].strip() if len(r) > 6 else ''
            try:
                if float(fail or 0) != 0:
                    continue
                lat_f = float(lat or 9999)
            except ValueError:
                continue
            remark = f"{dc}-{area.replace(' ','')}-{lat}ms"
            if speed:
                remark += f"-{speed}MB/s"
            rows.append((lat_f, dc, f"{ip}:{port}#{remark}"))
rows.sort(key=lambda x: x[0])
seen, out = set(), []
for _, _, line in rows:
    k = line.split('#')[0]
    if k not in seen:
        seen.add(k); out.append(line)
    if len(out) >= 100:
        break
open('cfdata-ipport.txt','w',encoding='utf-8').write('\n'.join(out)+'\n')
best = {}
for _, dc, line in rows:
    fn = REGION.get(dc) or ('US-best.txt' if dc in US else None)
    if fn:
        best.setdefault(fn, [])
        if line.split('#')[0] not in [x.split('#')[0] for x in best[fn]] and len(best[fn]) < 20:
            best[fn].append(line)
for fn, lines in best.items():
    open(fn,'w',encoding='utf-8').write('\n'.join(lines)+'\n')
print(len(out), {k: len(v) for k,v in best.items()})
