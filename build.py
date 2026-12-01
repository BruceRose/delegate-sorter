"""Build Delegate-Sorter.html: a single offline file with SheetJS embedded."""
from pathlib import Path

root = Path(__file__).parent
template = (root / "src" / "app.html").read_text(encoding="utf-8")
lib = (root / "vendor" / "xlsx.full.min.js").read_text(encoding="utf-8")
if "</script" in lib.lower():
    lib = lib.replace("</script", r"<\/script").replace("</SCRIPT", r"<\/SCRIPT")
assert template.count("/*__SHEETJS__*/") == 1
out = template.replace("/*__SHEETJS__*/", lib)
for name in ("Delegate-Sorter.html", "index.html"):  # index.html is what GitHub Pages serves
    (root / name).write_text(out, encoding="utf-8")
print(f"Built Delegate-Sorter.html and index.html ({len(out) / 1024:.0f} KB)")
