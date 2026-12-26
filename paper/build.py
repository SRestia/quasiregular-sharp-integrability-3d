"""Build the PDF from the Markdown manuscript. Needs pandoc and XeLaTeX (Latin Modern fonts)."""
from pathlib import Path
import re, subprocess
NAME = 'quasiregular-sharp-integrability-3d'
DATE = '22 December 2026; English version 27 December 2026 (v1.1)'
D = Path(__file__).resolve().parent
T = D/'tmp'
T.mkdir(exist_ok=True)
s = (D.parent/'manuscript'/f'{NAME}.md').read_text('utf-8')

# title block: "# title", author line, optional abstract; the rest is the body
title = re.search(r'^# (.+)$', s, re.M)[1]
s = re.sub(r'^# .+\n+', '', s, count=1)
s = re.sub(r'^Shuo Zhang \(.*\n+', '', s, count=1, flags=re.M)
m = re.search(r'^\*\*Abstract\.\*\*\s*(.+?)\n\s*\n', s, re.M | re.S)
abstract = m[1] if m else ''
if m:
    s = s[:m.start()]+s[m.end():]
yaml = ('---\ntitle: |\n  '+title+'\nauthor: |\n  Shuo Zhang^[Independent researcher. ORCID [0009-0001-3612-7703](https://orcid.org/0009-0001-3612-7703).'
        ' AI-assisted work; see the repository README for contributions.]\ndate: "'+DATE+'"\n'
        + ('abstract: |\n  '+abstract.replace('\n', '\n  ')+'\n' if m else '')+'---\n\n')
s = re.sub(r'(?<!\n)\n(?=(?:[*-]|\d+\.) )', '\n\n', s)      # lists start their own block
s = re.sub(r'\[([^\]]+)\]\((?!https?:)[^)]*\)', r'\1', s)                # relative links have no target in the PDF
(T/'body.md').write_text(yaml+s, 'utf-8')
(T/'head.tex').write_text(r"""\usepackage{amssymb,graphicx}
\allowdisplaybreaks\raggedbottom
\newsavebox{\formula}
\newcommand{\displayfit}[2]{\sbox{\formula}{$\displaystyle #2$}\ifdim\wd\formula>#1\linewidth
\typeout{FIT \the\wd\formula\space on input line \the\inputlineno}\resizebox{#1\linewidth}{!}{\usebox{\formula}}\else\usebox{\formula}\fi}
\AtBeginDocument{\hypersetup{pdfauthor={Shuo Zhang}}}
""", 'utf-8')
subprocess.run(['pandoc', str(T/'body.md'), '-s', '-o', str(T/f'{NAME}.tex'),
                '-f', 'markdown-auto_identifiers+tex_math_dollars', '-H', str(T/'head.tex'),
                '-V', 'documentclass=article', '-V', 'fontsize=11pt', '-V', 'papersize=a4', '-V', 'geometry=margin=1in',
                '-V', 'colorlinks=true', '-V', 'linkcolor=black', '-V', 'urlcolor=blue'], check=True)


def display(m):
    x = m[1]
    tag = re.findall(r'\\tag\{(?:[^{}]|\{[^{}]*\})*\}', x)
    for t in tag:
        x = x.replace(t, '')
    x = re.sub(r'\n\s*\n', '\n', x.strip()).replace('{split}', '{aligned}').replace('{align*}', '{aligned}')
    return (r'\begin{equation*}\displayfit{'+('.88' if tag else '1')+'}{%\n'+x+'\n}'+''.join(tag)+r'\end{equation*}')


tex = (T/f'{NAME}.tex').read_text('utf-8')
tex = re.sub(r'(?<!\\)\\\[(.*?)(?<!\\)\\\]', display, tex, flags=re.S)
(T/f'{NAME}.tex').write_text(tex, 'utf-8')
for _ in range(2):
    subprocess.run(['xelatex', '-no-shell-escape', '-interaction=nonstopmode', '-halt-on-error', f'{NAME}.tex'],
                   cwd=T, check=True, stdout=subprocess.DEVNULL)
(D/f'{NAME}.pdf').write_bytes((T/f'{NAME}.pdf').read_bytes())
(D/f'{NAME}.tex').write_text(tex, 'utf-8')
