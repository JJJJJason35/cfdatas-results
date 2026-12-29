import csv, glob
def region_file(area, dc):
    a = area.lower()
    if 'hong kong' in a or dc == 'HKG':
        return 'HK-best.txt'
    if 'singapore' in a or dc == 'SIN':
        return 'SG-best.txt'
    if any(k in a for k in ('japan','tokyo','osaka')) or dc in ('NRT','KIX','HND'):
        return 'JP-best.txt'
    if any(k in a for k in ('united states','los angeles','san jose','seattle','chicago','dallas','ashburn','newark','atlanta','miami','phoenix','denver','portland','salt lake','houston','boston','new york')) or dc in ('LAX','SJC','SEA','ORD','DFW','IAD','EWR','ATL','MIA','PHX','DEN','PDX','SLC','IAH','BOS','JFK'):
        return 'US-best.txt'
    return None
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
            rows.append((lat_f, region_file(area, dc), f"{ip}:{port}#{remark}"))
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
for _, fn, line in rows:
    if fn:
        best.setdefault(fn, [])
        if line.split('#')[0] not in [x.split('#')[0] for x in best[fn]] and len(best[fn]) < 20:
            best[fn].append(line)
for fn in ('HK-best.txt','SG-best.txt','JP-best.txt','US-best.txt'):
    lines = best.get(fn, [])
    open(fn,'w',encoding='utf-8').write('\n'.join(lines)+'\n' if lines else '')
print(len(out), {k: len(v) for k,v in best.items()})
