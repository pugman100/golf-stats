"""Build courses.json (read by the app) from the course spreadsheet in data/.

Built to survive edits to the sheet:
- Columns are found by their header name, in any order. New columns are ignored,
  so adding columns never breaks anything. Missing optional columns are just blank.
- Only the sheets named "Courses" and "Tees" are read (other sheets, such as
  "Courses (old)" or "Notes", are ignored).
- A tee row is linked to its course by course_id, or by course name when course_id is blank.
- A course with no course_id gets one made from its name.
- Bad rows are skipped with a warning instead of stopping the build.

Usage: python tools/build_courses.py [data/norway-golf-courses.xlsx] [courses.json]
"""
import json, re, sys, unicodedata, datetime, glob
import openpyxl

ALIASES = {
    'id': ['course_id', 'id'],
    'name': ['name', 'course', 'course_name'],
    'club': ['club'],
    'kommune': ['kommune', 'municipality'],
    'address': ['address', 'adresse'],
    'postal': ['postal_code', 'postcode', 'zip', 'postnummer'],
    'city': ['city', 'poststed', 'town'],
    'holes': ['holes', 'hull'],
    'country': ['country', 'land'],
    'lat': ['latitude', 'lat'],
    'lng': ['longitude', 'lng', 'lon', 'long'],
    'web': ['website', 'web', 'url'],
    # tees
    'course_id': ['course_id'],
    'course_name': ['course_name', 'course', 'name'],
    'tee': ['tee', 'tee_name'],
    'gender': ['gender', 'sex', 'kjonn'],
    'par': ['par'],
    'cr': ['course_rating', 'cr', 'rating'],
    'slope': ['slope_rating', 'slope'],
    'layout': ['layout', 'loop', 'bane'],
    'length': ['length_m', 'length', 'lengde'],
    'valid': ['valid_through', 'valid_to', 'valid'],
    'status': ['status'],
}


def norm(s):
    s = unicodedata.normalize('NFKD', str(s or '')).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9]+', '_', s.lower()).strip('_')


def slug(s):
    s = str(s or '').lower().replace('ø', 'o').replace('æ', 'ae').replace('å', 'a')
    return norm(s).replace('_', '-')


def find_sheet(wb, want):
    for ws in wb.worksheets:
        if norm(ws.title) == want:
            return ws
    return None


def rows(ws, fields):
    it = ws.iter_rows(values_only=True)
    head = [norm(h) for h in next(it, [])]
    col = {}
    for f in fields:
        for a in ALIASES[f]:
            if a in head:
                col[f] = head.index(a)
                break
    for n, r in enumerate(it, start=2):
        if not r or not any(v not in (None, '') for v in r):
            continue
        yield n, {f: (r[i] if i < len(r) else None) for f, i in col.items()}


def txt(v):
    if v is None:
        return ''
    if isinstance(v, float) and v.is_integer():
        v = int(v)
    return str(v).strip()


def num(v):
    if v in (None, ''):
        return None
    try:
        return float(str(v).replace(',', '.').strip())
    except ValueError:
        return None


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else (sorted(glob.glob('data/*.xlsx')) or [''])[0]
    out = sys.argv[2] if len(sys.argv) > 2 else 'courses.json'
    wb = openpyxl.load_workbook(src, read_only=True, data_only=True)
    cs = find_sheet(wb, 'courses') or wb.worksheets[0]
    courses, by_name, warn = {}, {}, []
    for n, r in rows(cs, ['id', 'name', 'club', 'kommune', 'address', 'postal', 'city', 'holes', 'country', 'lat', 'lng', 'web']):
        name = txt(r.get('name'))
        if not name:
            warn.append(f'Courses row {n}: no name, skipped')
            continue
        cid = slug(txt(r.get('id')) or name)
        lat, lng = num(r.get('lat')), num(r.get('lng'))
        if lat is not None and not (-90 <= lat <= 90) or lng is not None and not (-180 <= lng <= 180):
            warn.append(f'Courses row {n}: coordinates out of range, left out')
            lat = lng = None
        c = {'id': cid, 'name': name}
        for k in ('club', 'address', 'postal', 'city', 'kommune', 'holes', 'country', 'web'):
            v = txt(r.get(k))
            if v:
                c[k] = v
        if lat is not None and lng is not None:
            c['lat'], c['lng'] = round(lat, 6), round(lng, 6)
        c['tees'] = []
        if cid in courses:
            warn.append(f'Courses row {n}: course_id {cid} used twice, later row wins')
        courses[cid] = c
        by_name[norm(name)] = cid
    ts = find_sheet(wb, 'tees')
    if ts is not None:
        for n, r in rows(ts, ['course_id', 'course_name', 'tee', 'gender', 'par', 'cr', 'slope', 'layout', 'length', 'valid', 'status']):
            cid = slug(txt(r.get('course_id'))) or by_name.get(norm(txt(r.get('course_name'))))
            if cid not in courses:
                warn.append(f'Tees row {n}: course "{txt(r.get("course_id")) or txt(r.get("course_name"))}" not found, skipped')
                continue
            tee = txt(r.get('tee'))
            cr, sl, par = num(r.get('cr')), num(r.get('slope')), num(r.get('par'))
            if not tee or (cr is None and sl is None and par is None):
                warn.append(f'Tees row {n}: no tee name or no numbers, skipped')
                continue
            g = txt(r.get('gender')).upper()[:1]
            g = {'K': 'W', 'D': 'W', 'F': 'W', 'H': 'M'}.get(g, g)
            t = {'tee': tee}
            if g in ('M', 'W'):
                t['g'] = g
            for k, v in (('par', par), ('cr', cr), ('slope', sl)):
                if v is not None:
                    t[k] = round(v, 1) if k == 'cr' else int(round(v))
            for k in ('layout', 'status'):
                v = txt(r.get(k))
                if v:
                    t[k] = v
            v, ln = num(r.get('valid')), num(r.get('length'))
            if v:
                t['valid'] = int(v)
            if ln:
                t['len'] = int(ln)
            courses[cid]['tees'].append(t)
    for c in courses.values():
        if not c['tees']:
            del c['tees']
    data = {
        'built': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M UTC'),
        'source': src.split('/')[-1],
        'courses': sorted(courses.values(), key=lambda c: c['name'].lower()),
    }
    with open(out, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, separators=(',', ':'))
    for w in warn:
        print('warning:', w)
    print(f'{len(data["courses"])} courses, {sum(len(c.get("tees", [])) for c in data["courses"])} tees -> {out}')


if __name__ == '__main__':
    main()
