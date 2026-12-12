"""Events & public holidays (client list, 12.12.2026).

Source of truth: the Google Sheet "Enjoy Moldova – Events & Holidays (site)" (tabs Events, Holidays).
The build reads the local copies in _build/data/; `python _build/events.py --pull` refreshes them from the Sheet
(works once the Sheet is shared "anyone with the link can view"). The pages also re-read the Sheet live in the browser.
"""
import csv, datetime, os, re, sys, unicodedata, urllib.request

SHEET_ID = '15BWcxohbpM1jumvGOH-OzBqt9Owa4ev8c7tno33Y_DQ'
SHEET_CSV = 'https://docs.google.com/spreadsheets/d/' + SHEET_ID + '/gviz/tq?tqx=out:csv&sheet={}'
DATA = os.path.join(os.path.dirname(__file__), 'data')
MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
FESTIVAL_CATS = ('Festival', 'Traditions')  # Destinations → Festivals; every other category → Events & holidays
CATS = FESTIVAL_CATS + ('Wine & Gastronomy', 'Concert', 'Show', 'Exhibition', 'Sport', 'Forum / Conference')


def slug(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')[:60]


def _date(s):
    """2027-05-23, 23.05.2027 or 5/23/2027 (Google Sheets shows typed dates in the sheet's locale)."""
    s = (s or '').strip().split(' ')[0]
    if not s:
        return None
    if '.' in s:
        d, m, y = s.split('.'); return datetime.date(int(y), int(m), int(d))
    if '/' in s:
        m, d, y = s.split('/'); return datetime.date(int(y), int(m), int(d))
    return datetime.date.fromisoformat(s[:10])


def load():
    """Events (cleaned, checked) and holidays. Problems are printed, never silently dropped."""
    rows, seen, problems = [], set(), []
    for n, r in enumerate(csv.DictReader(open(os.path.join(DATA, 'events-2027.csv'), encoding='utf-8')), 2):
        r = {k.strip(): (v or '').strip() for k, v in r.items() if k}
        if not r.get('event'):
            continue
        try:
            r['start'], r['end'] = _date(r.get('date_start')), _date(r.get('date_end'))
        except ValueError:
            problems.append(f'row {n} {r["event"]}: date is not YYYY-MM-DD'); r['start'] = r['end'] = None
        if r['category'] not in CATS:
            problems.append(f'row {n} {r["event"]}: unknown category "{r["category"]}"')
        if r['month'] not in MONTHS and not r['start']:
            problems.append(f'row {n} {r["event"]}: no month and no date')
        r['m'] = r['start'].month if r['start'] else (MONTHS.index(r['month']) + 1 if r['month'] in MONTHS else 0)
        r['slug'] = slug(r['event'])
        if r['slug'] in seen:
            problems.append(f'row {n} {r["event"]}: duplicate')
            continue
        seen.add(r['slug']); rows.append(r)
    for p in problems:
        print('EVENTS:', p)
    hol = [dict(h, start=_date(h['date_start']), end=_date(h['date_end'])) for h in csv.DictReader(open(os.path.join(DATA, 'holidays-2027.csv'), encoding='utf-8'))]
    rows.sort(key=lambda r: (r['m'] or 13, r['start'] or datetime.date.max, r['event'].lower()))
    return rows, hol, problems


def when(r):
    """'15 January 2027', '27–31 January 2027', '30 March – 4 April 2027' or 'May 2027 · date TBC'."""
    s, t = r['start'], r['end']
    if not s:
        return f'{MONTHS[r["m"] - 1]} 2027 · date TBC' if r['m'] else 'Date TBC'
    if not t or t == s:
        return f'{s.day} {MONTHS[s.month - 1]} {s.year}'
    if t.month == s.month:
        return f'{s.day}–{t.day} {MONTHS[s.month - 1]} {s.year}'
    return f'{s.day} {MONTHS[s.month - 1]} – {t.day} {MONTHS[t.month - 1]} {t.year}'


def pull():
    """Refresh the local copies from the Google Sheet."""
    for tab, name in (('Events', 'events-2027.csv'), ('Holidays', 'holidays-2027.csv')):
        data = urllib.request.urlopen(SHEET_CSV.format(tab), timeout=30).read().decode('utf-8')
        assert data.lstrip().startswith(('"month"', 'month', '"date_start"', 'date_start')), f'{tab}: the Sheet is not public yet'
        open(os.path.join(DATA, name), 'w', encoding='utf-8', newline='').write(data)
        print('pulled', tab)


if __name__ == '__main__':
    if '--pull' in sys.argv:
        pull()
    ev, hol, bad = load()
    assert when({'start': datetime.date(2027, 3, 30), 'end': datetime.date(2027, 4, 4), 'm': 3}) == '30 March – 4 April 2027'
    assert when({'start': None, 'end': None, 'm': 5}) == 'May 2027 · date TBC'
    assert _date('23.05.2027') == _date('5/23/2027') == _date('2027-05-23') == datetime.date(2027, 5, 23)
    print(len(ev), 'events,', sum(r['category'] in FESTIVAL_CATS for r in ev), 'festivals,', len(hol), 'holidays,', len(bad), 'problems')
