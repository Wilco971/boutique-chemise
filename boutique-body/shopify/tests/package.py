"""Verify the Shopify CLI output against the generated sources, then extract for QA."""
import hashlib, json, os, sys
from pathlib import Path
from zipfile import ZipFile

root = Path(__file__).resolve().parents[1]
src = root / 'theme'
archive = root / 'CurveSonnet-1.0.0.zip'
with ZipFile(archive) as z:
    assert z.testzip() is None
    names = {i.filename for i in z.infolist() if not i.is_dir()}
    assert len(names) == sum(not i.is_dir() for i in z.infolist())
    assert names == {a.relative_to(src).as_posix() for a in src.rglob('*') if a.is_file()}
    for name in sorted(names):
        assert name.split('/')[0] in ('assets','config','layout','locales','sections','snippets','templates')
        assert z.read(name) == (src/name).read_bytes(), name
    assert json.loads(z.read('config/settings_data.json'))['current']['prelaunch'] is True
    if len(sys.argv)>1:
        target = Path(sys.argv[1])
        target.mkdir(parents=True,exist_ok=False)
        z.extractall(target)
digest = hashlib.sha256(archive.read_bytes()).hexdigest()
(root/'controle'/'theme.sha256').write_text(f'{digest}  {archive.name}\n')
print(f'{len(names)} theme files verified · {digest}')
