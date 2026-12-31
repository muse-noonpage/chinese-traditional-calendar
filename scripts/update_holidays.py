#!/usr/bin/env python3
"""自动更新法定放假/调休 (仓库内自运行, 由 GitHub Actions 定时触发).

数据源: NateScarlet/holiday-cn 结构化 JSON, papers 字段指向国务院 gov.cn 原文.
未公布年份返回 404 -> 静默退出. 已含该年份休/班的 ICS 文件跳过 (幂等).
连续假期合并为一条跨天横条「春节假期（休）」, 单日假期并入节日标题,
调休上班标「班（春节调休）」.
"""
import argparse, hashlib, json, pathlib, re, sys, urllib.request, urllib.error
from datetime import date, timedelta, datetime, timezone

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = 'https://raw.githubusercontent.com/NateScarlet/holiday-cn/master/{year}.json'
KNOWN = {'元旦', '春节', '清明节', '劳动节', '端午节', '中秋节', '国庆节', '国庆中秋'}
BASE = {'元旦': '元旦', '元旦节': '元旦', '春节': '春节', '清明节': '清明', '劳动节': '劳动节',
        '端午节': '端午节', '中秋节': '中秋节', '国庆节': '国庆节', '国庆中秋': '国庆节'}

def fetch(year):
    req = urllib.request.Request(SRC.format(year=year),
                                 headers={'User-Agent': 'chinese-traditional-calendar-updater'})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.loads(r.read().decode('utf-8'))
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return None
        raise

def validate(year, data):
    assert data.get('year') == year, 'year mismatch'
    papers = data.get('papers') or []
    assert any('gov.cn' in p for p in papers), 'no gov.cn source'
    days = data.get('days') or []
    assert 20 <= len(days) <= 60, f'unusual day count {len(days)}'
    seen = set()
    for d in days:
        assert d['name'] in KNOWN, f"unknown holiday {d['name']}"
        assert date.fromisoformat(d['date']).year == year, f"date out of year {d['date']}"
        assert isinstance(d['isOffDay'], bool)
        assert d['date'] not in seen, f"duplicate {d['date']}"
        seen.add(d['date'])
    return days

def esc(s):
    return s.replace('\\', '\\\\').replace(';', '\\;').replace(',', '\\,').replace('\n', '\\n')

def fold(line):
    out, cur = [], ''
    for ch in line:
        if len((cur + ch).encode()) > (75 if not out else 74):
            out.append(cur); cur = ' ' + ch
        else:
            cur += ch
    out.append(cur)
    return '\r\n'.join(out)

def make_event(start, end_exclusive, title, desc):
    uid = hashlib.sha1(f'{start.isoformat()}|{end_exclusive.isoformat()}|{title}'.encode()).hexdigest()[:16]
    stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')
    lines = ['BEGIN:VEVENT', f'UID:cn-trad-{uid}@muse', f'DTSTAMP:{stamp}',
             f'DTSTART;VALUE=DATE:{start:%Y%m%d}', f'DTEND;VALUE=DATE:{end_exclusive:%Y%m%d}',
             f'SUMMARY:{esc(title)}', 'CATEGORIES:法定放假与调休',
             f'DESCRIPTION:{esc(desc)}', 'TRANSP:TRANSPARENT', 'END:VEVENT']
    return '\r\n'.join(fold(l) for l in lines) + '\r\n'

def existing_off_work(text, year):
    """Expand existing 休/班 events (incl. multi-day bars) to covered dates."""
    t = re.sub(r'\r?\n[ \t]', '', text)
    got = set()
    for m in re.finditer(r'DTSTART;VALUE=DATE:(\d{8})\r?\nDTEND;VALUE=DATE:(\d{8})\r?\nSUMMARY:(?:[^\n]*（(休)）|班（[^\n]*）)', t):
        d = date(int(m.group(1)[:4]), int(m.group(1)[4:6]), int(m.group(1)[6:]))
        end = date(int(m.group(2)[:4]), int(m.group(2)[4:6]), int(m.group(2)[6:]))
        while d < end:
            if d.year == year:
                got.add((d.isoformat(), m.group(3) or '班'))
            d += timedelta(days=1)
    return got

def patch_file(path, year, days):
    text = path.read_bytes().decode('utf-8')
    want = {(d['date'], '休' if d['isOffDay'] else '班') for d in days}
    if want <= existing_off_work(text, year):
        return False
    # group consecutive off-days into periods
    off = sorted((date.fromisoformat(d['date']), BASE[d['name']]) for d in days if d['isOffDay'])
    periods = []
    for d, base in off:
        if periods and d <= periods[-1][1] + timedelta(days=1):
            periods[-1][1] = max(periods[-1][1], d)
            if base not in periods[-1][2]:
                periods[-1][2].append(base)
        else:
            periods.append([d, d, [base]])
    new_events = []
    for start, end, bases in periods:
        n = (end - start).days + 1
        if n >= 2:
            new_events.append(make_event(
                start, end + timedelta(days=1), '·'.join(bases) + '假期（休）',
                f'法定放假：{start.isoformat()} 至 {end.isoformat()}，共{n}天；以国务院公布为准'))
        else:
            base = bases[0]
            # merge into festival event of that day if present
            pat = re.compile(r'(DTSTART;VALUE=DATE:' + start.strftime('%Y%m%d') +
                             r'\r\nDTEND;VALUE=DATE:\d{8}\r\nSUMMARY:)(' + re.escape(base) + r')(\r\n)')
            text2, cnt = pat.subn(r'\g<1>\g<2>（休）\g<3>', text, count=1)
            if cnt:
                text = text2
            else:
                new_events.append(make_event(start, start + timedelta(days=1), f'{base}（休）',
                                             f'法定放假：{base}；以国务院公布为准'))
    for d in days:
        if not d['isOffDay']:
            dt = date.fromisoformat(d['date']); base = BASE[d['name']]
            new_events.append(make_event(dt, dt + timedelta(days=1), f'班（{base}调休）',
                                         f'法定调休上班：{base}；以国务院公布为准'))
    assert text.rstrip().endswith('END:VCALENDAR')
    text = text.rstrip()[:-len('END:VCALENDAR')] + ''.join(new_events) + 'END:VCALENDAR\r\n'
    path.write_bytes(text.encode('utf-8'))
    return True

def target_files(year):
    files = [ROOT / 'calendar-current.ics', ROOT / 'festival' / 'current.ics']
    seg_start = 1970 + (year - 1970) // 50 * 50
    files.append(ROOT / f'calendar-{seg_start}-{seg_start + 49 if seg_start < 2220 else 2270}.ics')
    if 2027 <= year <= 2046:
        files.append(ROOT / 'calendar.ics')
    return [f for f in files if f.exists()]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--year', type=int, default=date.today().year + 1)
    args = ap.parse_args()
    data = fetch(args.year)
    if data is None:
        print(json.dumps({'status': 'not_published', 'year': args.year}, ensure_ascii=False)); return
    days = validate(args.year, data)
    changed = [f.name for f in target_files(args.year) if patch_file(f, args.year, days)]
    print(json.dumps({'status': 'updated' if changed else 'no_change', 'year': args.year,
                      'off': sum(1 for d in days if d['isOffDay']),
                      'work': sum(1 for d in days if not d['isOffDay']),
                      'files': changed}, ensure_ascii=False))

if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        print(json.dumps({'status': 'error', 'error': str(e)}, ensure_ascii=False)); sys.exit(1)
