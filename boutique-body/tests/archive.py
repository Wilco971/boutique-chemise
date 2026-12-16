"""Build the offline preview from the verified static store, with no internal files."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

root = Path(__file__).resolve().parent.parent
public = root / 'public'
target = root / 'controle' / 'CurveSonnet.zip'
files = sorted(p for p in public.rglob('*') if p.is_file())
if not (public / 'index.html').is_file():
    raise FileNotFoundError('Build public/ first')
with ZipFile(target, 'w') as archive:
    for source in files:
        relative = source.relative_to(public)
        if source.is_symlink() or any(part.startswith('.') for part in relative.parts):
            raise ValueError(f'Unexpected file {relative}')
        entry = ZipInfo(relative.as_posix(), date_time=(2026, 12, 16, 0, 0, 0))
        entry.create_system = 3
        entry.external_attr = 0o100644 << 16
        archive.writestr(entry, source.read_bytes(), compress_type=ZIP_DEFLATED, compresslevel=9)
with ZipFile(target) as archive:
    if archive.testzip() is not None:
        raise ValueError('ZIP failed verification')
    for source in files:
        if archive.read(source.relative_to(public).as_posix()) != source.read_bytes():
            raise ValueError(f'Archive differs for {source}')
print(f'{target.name} verified, {len(files)} files')
