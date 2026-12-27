import calendar, datetime as dt, json, random, time, urllib.request
from telefon import *

PKG = begin('uz.mtm.hisobot', 'ilova.apk')
start(wait=25)
adb('forward', 'tcp:18765', 'tcp:18765', check=True)


def api(method, path, body=None):
    r = urllib.request.Request('http://127.0.0.1:18765' + path, method=method, data=None if body is None else json.dumps(body).encode(),
                               headers={'Content-Type': 'application/json', 'X-Requested-With': 'mtm'})
    for i in range(20):
        try:
            return json.load(urllib.request.urlopen(r, timeout=20))
        except urllib.error.HTTPError as e:
            raise SystemExit(f'{method} {path}: {e.code} {e.read()[:300]}')
        except OSError:
            time.sleep(3)
    raise SystemExit('Ichki server javob bermadi')


# namuna ma'lumot: haqiqiy bog'cha yoki odam emas
P=[('Картошка','кг',5000,40,120,.12),
     ('Гўшт (мол)','кг',95000,6,30,.05),
     ('Гуруч','кг',16000,18,40,.04),
     ('Сут','л',12000,10,160,.15),
     ('Нон','дона',3500,0,900,1),
     ('Сабзи','кг',4500,15,45,.03),
     ('Пиёз','кг',4000,12,40,.03),
     ('Сариёғ','кг',88000,3,9,.01),
     ('Шакар','кг',13000,9,25,.03),
     ('Тухум','дона',1500,60,600,.5),
     ('Макарон','кг',11000,8,22,.03),
     ('Ўсимлик ёғи','л',19000,5,18,.01)]
random.seed(4)
d0 = dt.datetime.strptime(sh('date', '+%Y-%m-%d'), '%Y-%m-%d')
y, m = d0.year, d0.month
old = [r for r in api('GET', '/api/reports') if (r['year'], r['month']) == (y, m)]
rid = old[0]['id'] if old else api('POST', '/api/reports', {'year': y, 'month': m})['id']
api('PUT', f'/api/reports/{rid}/meta', {'tuman': 'Namuna tumani', 'mtm': '1-son', 'omborchi': 'N. Namunayeva', 'mudira': 'M. Namunayeva', 'staff_count': 14})
api('PUT', f'/api/reports/{rid}/products', {'items': [dict(name=a, unit=u, price=p, opening=o, incoming=i, norm=n) for a, u, p, o, i, n in P]})
R = api('GET', f'/api/reports/{rid}')
en, ch = [], []
work = [d for d in range(1, calendar.monthrange(y, m)[1] + 1) if d not in R['days_off'] and (d <= d0.day or d0.day < 5)]
for d in work:
    ch += [dict(grp='katta', day=d, cnt=random.randint(48, 56)), dict(grp='kichik', day=d, cnt=random.randint(24, 30))]
    for p in R['products']:
        day = ((p['opening'] or 0) + (p['incoming'] or 0)) / 23
        for g, k in (('katta', .55), ('kichik', .25), ('xodim', .1)):
            if random.random() < .85:
                en.append(dict(product_id=p['id'], grp=g, day=d, qty=round(day * k * random.uniform(.8, 1.1), 0 if p['unit'] == 'дона' else 1)))
api('PUT', f'/api/reports/{rid}/entries', {'items': en})
api('PUT', f'/api/reports/{rid}/children', {'items': ch})
sh('am', 'force-stop', PKG)
start(wait=20)
settle(90)
for i, n in enumerate(('kunlik', 'jadval', 'mahsulotlar', 'hisobot', 'sozlamalar')):
    close_anr()
    old = small()
    for _ in range(4 if i else 1):
        at(.14 + .18 * i, .93, 15)
        # pastki menyudan tashqari qismi almashganini tekshiradi (oxirgi ikki rasm bir xil bo'lib qolmasin)
        if sum(abs(x - y) for x, y in zip(old[:5000], small()[:5000])) / 5000 > 2:
            break
        print('ekran almashmadi:', n)
    shot(f'0{i + 1}-{n}')
