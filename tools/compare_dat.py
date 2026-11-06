"""Сравнение двух KRL .dat по значениям переменных.

Пример:
    python tools/compare_dat.py old.dat new.dat
    python tools/compare_dat.py old.dat new.dat --only "XS|VCD" --tol 0.001

Сравниваются все DECL в DEFDAT поле за полем, числа с допуском --tol.
Различия в заголовке (&ACCESS, &REL, &PARAM) и пробелах не учитываются.
"""
import argparse
import re
import sys

DECL_RE = re.compile(r'^\s*DECL\s+(?:GLOBAL\s+)?(\w+)\s+(\w+)(\[[^\]]*\])?\s*=\s*(.*?)\s*$', re.I)
TOKEN_RE = re.compile(r'"[^"]*"|[{},]|[^\s{},]+')


def flatten(value):
    """{X 1, W {A 2}} -> {'X': '1', 'W.A': '2'}; простое значение -> {'': value}."""
    tokens = TOKEN_RE.findall(value)
    if not tokens or tokens[0] != '{':
        return {'': value.strip()}
    fields, path, key = {}, [], None
    for tok in tokens[1:]:
        if tok == '{':
            path.append(key)
            key = None
        elif tok == '}':
            if key is not None:
                fields['.'.join(path + [key])] = ''
            if not path:
                break
            path.pop()
            key = None
        elif tok == ',':
            key = None
        elif key is None:
            key = tok.rstrip('[]')
        else:
            fields['.'.join(path + [key])] = tok
            key = None
    return fields


def load(path):
    decls = {}
    with open(path, encoding='latin-1') as f:
        for line in f:
            m = DECL_RE.match(line)
            if m:
                decls[m.group(2).upper()] = (m.group(1).upper(), flatten(m.group(4)))
    return decls


def same(a, b, tol):
    if a == b:
        return True
    try:
        return abs(float(a) - float(b)) <= tol
    except (TypeError, ValueError):
        return False


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('old')
    ap.add_argument('new')
    ap.add_argument('--tol', type=float, default=1e-4, help='допуск для чисел (по умолчанию 1e-4)')
    ap.add_argument('--only', help='регулярное выражение по имени переменной')
    args = ap.parse_args()

    old, new = load(args.old), load(args.new)
    name_filter = re.compile(args.only, re.I) if args.only else None
    diffs = 0
    for name in sorted(set(old) | set(new)):
        if name_filter and not name_filter.search(name):
            continue
        if name not in new:
            print(f'{name}: только в {args.old}')
            diffs += 1
            continue
        if name not in old:
            print(f'{name}: только в {args.new}')
            diffs += 1
            continue
        (_, a), (_, b) = old[name], new[name]
        changed = []
        for key in sorted(set(a) | set(b)):
            if not same(a.get(key), b.get(key), args.tol):
                try:
                    delta = f' (d={float(b[key]) - float(a[key]):+.4f})'
                except (KeyError, TypeError, ValueError):
                    delta = ''
                changed.append(f'{key or "value"}: {a.get(key)} -> {b.get(key)}{delta}')
        if changed:
            diffs += 1
            print(f'{name}: ' + '; '.join(changed))

    print(f'\nРазличается переменных: {diffs}' if diffs else 'Совпадают.')
    return 1 if diffs else 0


if __name__ == '__main__':
    sys.exit(main())
