#!/usr/bin/env python3
"""Check that a translated paper keeps the mathematics of the original.

Usage: python3 check-translation.py papers/06-diagonal-conjecture [pl]

Compares papers/<dir>/main.tex with main-<lang>.tex (default: pl) and reports:
  - math segments ($...$, \\(...\\), \\[...\\], display environments) that differ,
    after mapping decimal commas {,} back to points and ignoring \\text{...} contents;
  - \\ref, \\eqref, \\cite, \\label and \\bibitem keys that differ;
  - counts of every \\begin{env} that differ;
  - decimal points left in the translation's math (Polish uses 1{,}5, not 1.5).
Exit status 0 when everything matches, 1 otherwise.
"""
import re
import sys
from collections import Counter
from pathlib import Path

DISPLAY = r'(?:equation|align|gather|multline|eqnarray|displaymath)\*?'


def body(text):
    text = re.sub(r'(?<!\\)%.*', '', text)
    return text.split(r'\begin{document}', 1)[1]


def math_segments(text):
    t = text.split(r'\begin{thebibliography}')[0]
    t = t.replace(r'\$', '')
    segs = re.findall(r'\\begin\{(' + DISPLAY + r')\}(.+?)\\end\{\1\}', t, re.S)
    segs = [s for _, s in segs]
    t = re.sub(r'\\begin\{(' + DISPLAY + r')\}.+?\\end\{\1\}', ' ', t, flags=re.S)
    segs += re.findall(r'\\\[(.+?)\\\]', t, re.S)
    segs += re.findall(r'\\\((.+?)\\\)', t, re.S)
    t = re.sub(r'\\\[.+?\\\]|\\\(.+?\\\)', ' ', t, flags=re.S)
    segs += re.findall(r'\$\$(.+?)\$\$', t, re.S)
    t = re.sub(r'\$\$.+?\$\$', ' ', t, flags=re.S)
    segs += re.findall(r'\$(.+?)\$', t, re.S)
    return segs


def norm(seg, translated):
    """In the English source {,} is a thousands separator (23{,}400) and . is the decimal point.
    In the Polish translation {,} is the decimal comma (1{,}5) and \\, between digits separates
    thousands (23\\,400). Both are mapped to one form before comparing."""
    seg = re.sub(r'\\(?:text|textup|textnormal|mbox|textrm|textit)\{[^{}]*\}', r'\\text{}', seg)
    if translated:
        seg = re.sub(r'(?<=\d)\\,(?=\d{3}(?!\d))', '<thousands>', seg).replace('{,}', '.')
    else:
        seg = seg.replace('{,}', '<thousands>')
    return re.sub(r'\s+', ' ', seg).strip()


def keys(text, pattern):
    out = Counter()
    for m in re.findall(pattern, text):
        for k in m.split(','):
            out[k.strip()] += 1
    return out


def compare(name, a, b, problems):
    if a != b:
        problems.append(f'{name}: only in original {dict(a - b)}; only in translation {dict(b - a)}')


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    d = Path(sys.argv[1])
    lang = sys.argv[2] if len(sys.argv) > 2 else 'pl'
    src, tr = body((d / 'main.tex').read_text()), body((d / f'main-{lang}.tex').read_text())
    problems = []
    m_src, m_tr = math_segments(src), math_segments(tr)
    compare('math', Counter(norm(x, False) for x in m_src), Counter(norm(x, lang == 'pl') for x in m_tr), problems)
    if problems and '<thousands>' in problems[-1]:
        problems.append('hint: English 23{,}400 is twenty-three thousand; in Polish write 23\\,400 (1{,}5 is a decimal)')
    compare('refs', keys(src, r'\\(?:eq)?ref\{([^}]+)\}'), keys(tr, r'\\(?:eq)?ref\{([^}]+)\}'), problems)
    compare('cites', keys(src, r'\\cite(?:\[[^]]*\])?\{([^}]+)\}'), keys(tr, r'\\cite(?:\[[^]]*\])?\{([^}]+)\}'), problems)
    compare('labels', keys(src, r'\\label\{([^}]+)\}'), keys(tr, r'\\label\{([^}]+)\}'), problems)
    compare('bibitems', keys(src, r'\\bibitem\{([^}]+)\}'), keys(tr, r'\\bibitem\{([^}]+)\}'), problems)
    compare('environments', Counter(re.findall(r'\\begin\{([^}]+)\}', src)), Counter(re.findall(r'\\begin\{([^}]+)\}', tr)), problems)
    if lang == 'pl':
        points = sorted({s for s in m_tr if re.search(r'\d\.\d', re.sub(r'\\(?:tag|label)\{[^}]*\}', '', s).replace('{,}', ''))})
        if points:
            problems.append('decimal points in Polish math (use {,}): ' + ' | '.join(points[:10]))
    print(f'{d.name}: {len(m_src)} math segments in the original, {len(m_tr)} in the translation')
    for p in problems:
        print('  MISMATCH', p)
    print('  OK' if not problems else f'  {len(problems)} problem(s)')
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main())
