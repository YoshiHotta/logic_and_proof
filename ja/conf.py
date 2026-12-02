from pathlib import Path
from runpy import run_path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
# Reuse the original Lean directive and LaTeX proof macros.
globals().update({
    name: value
    for name, value in run_path(str(ROOT / 'conf.py')).items()
    if not name.startswith('_')
})

project = '論理と証明'
language = 'ja'
today_fmt = '%Y年%m月%d日'
latex_docclass = {'manual': 'report', 'howto': 'article'}
latex_use_xindy = False
latex_additional_files = [f'../{name}' for name in latex_additional_files]
latex_documents = [
    (master_doc, 'logic_and_proof_ja.tex', project,
     latex_documents[0][3], 'manual'),
]
templates_path = ['../_templates']
html_static_path = ['../_static']
html_favicon = '../_static/favicon.ico'
html_output_encoding = 'utf-8'

latex_elements = {
    **latex_elements,
    'polyglossia': '',
    'fncychap': '',
    'releasename': '原著版',
    'preamble': latex_elements['preamble'] + r'''
\usepackage{xeCJK}
\setCJKmainfont{Noto Serif CJK JP}[AutoFakeSlant=0.15]
\setCJKsansfont{Noto Sans CJK JP}[AutoFakeSlant=0.15]
\setCJKmonofont{Noto Sans Mono CJK JP}
\renewcommand{\contentsname}{目次}
\renewcommand{\indexname}{索引}
\renewcommand{\bibname}{参考文献}
\setlength{\headheight}{14pt}
\titleformat{\chapter}[display]{\normalfont\huge\bfseries}{第\thechapter 章}{20pt}{\Huge}
''',
}
