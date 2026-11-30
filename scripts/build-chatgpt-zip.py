"""打包给 ChatGPT「上传技能」用的 zip：dist/file-naming-convention.zip

zip 内结构（一个顶层文件夹，里面恰好一个 SKILL.md）：
    file-naming-convention/SKILL.md
    file-naming-convention/agents/openai.yaml
用法：python scripts/build-chatgpt-zip.py
"""
import pathlib
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL = 'file-naming-convention'
SRC = ROOT / 'skills' / SKILL
OUT = ROOT / 'dist' / f'{SKILL}.zip'

OUT.parent.mkdir(exist_ok=True)
files = sorted(p for p in SRC.rglob('*') if p.is_file() and '__pycache__' not in p.parts)
with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED) as z:
    for p in files:
        z.write(p, f'{SKILL}/{p.relative_to(SRC).as_posix()}')

names = zipfile.ZipFile(OUT).namelist()
assert sum(n.lower().endswith('/skill.md') for n in names) == 1, names
assert {n.split('/')[0] for n in names} == {SKILL}, names
print(OUT)
for n in names:
    print('  ', n)
