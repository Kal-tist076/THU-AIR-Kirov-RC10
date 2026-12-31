"""Build and verify a portable RC 10 model archive with the standard library."""
from pathlib import Path
import hashlib
import zipfile

root = Path(__file__).resolve().parent
model = root / "kirov"
names = {"kirov", "kirov__fit00", "kirov__fit12"}
for extension in ("tmc", "tmd"):
    if {p.stem for p in model.glob("*." + extension)} != names:
        raise ValueError("Expected empty, half and full payload configurations")
files = sorted(p for p in model.iterdir() if p.suffix in {".ttx", ".tmb", ".tmc", ".tmd"})
files += [model / "LICENSE.txt", root / "安装说明.txt"]
if not (model / "kirov.tmb").is_file() or len(files) != 26:
    raise ValueError("Check model resources and manifest")
out = root / "dist" / "THU_AIR_Kirov_RC10_v1.0.zip"
out.parent.mkdir(exist_ok=True)
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
    for path in files:
        archive.write(path, path.relative_to(root).as_posix())
with zipfile.ZipFile(out) as archive:
    for path in files:
        if archive.read(path.relative_to(root).as_posix()) != path.read_bytes():
            raise ValueError(path.name)
digest = hashlib.sha256(out.read_bytes()).hexdigest()
out.with_suffix(".sha256").write_text(digest + "  " + out.name + "\n", encoding="ascii")
print(out.name, digest)
