"""Check local Markdown navigation and public destinations without network access."""
import re
from pathlib import Path
from urllib.parse import urlsplit

root = Path(__file__).resolve().parent
pages = list(root.glob("*.md"))
targets = set()
for page in pages:
    for target in re.findall(r"\]\(([^)\s]+)", page.read_text(encoding="utf-8")):
        url = urlsplit(target)
        if url.scheme == "https" and url.hostname and not url.username:
            targets.add(target)
        elif url.scheme == "mailto" and "@" in url.path:
            continue
        elif not url.scheme and not url.netloc:
            local = (root / url.path).resolve() if url.path else page
            if not local.is_relative_to(root) or not local.is_file():
                raise SystemExit(f"Missing local target in {page.name}")
        else:
            raise SystemExit(f"Check link scheme in {page.name}")

for slug in ("ANTICOAG_FAERS_2026", "review-evidence-qc",
             "iv-vancomycin-review-qc", "beyond-vancomycin-review-qc"):
    if "https://github.com/ahmedalaqab33-source/" + slug not in targets:
        raise SystemExit("Missing software link for " + slug)
if "https://ahmedalaqab33-source.github.io/ahmed-alaqab-academic-website/" not in targets:
    raise SystemExit("Missing website link")
print(f"Checked navigation across {len(pages)} Markdown files")
