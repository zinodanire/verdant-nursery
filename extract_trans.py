import re
from pathlib import Path

pattern = re.compile(r'{%\s*trans\s+"([^"]+)"\s*%}')

texts = set()

for file in Path("templates").rglob("*.html"):
    content = file.read_text(encoding="utf-8", errors="ignore")

    for match in pattern.findall(content):
        texts.add(match)

with open("translations.txt", "w", encoding="utf-8") as f:
    for text in sorted(texts):
        f.write(text + "\n")

print(f"تم استخراج {len(texts)} جملة.")