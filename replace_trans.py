import re
from pathlib import Path

# ==========================
# قراءة ملف الترجمات
# ==========================

translations = {}

with open("translations_ready.txt", "r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()

        if not line or "|" not in line:
            continue

        ar, fr = line.split("|", 1)

        translations[ar] = fr


# ==========================
# البحث في جميع ملفات HTML
# ==========================

pattern = re.compile(
    r'{%\s*trans\s+"([^"]+)"\s*%}'
)

count = 0

for html in Path("templates").rglob("*.html"):

    text = html.read_text(encoding="utf-8")

    def replace(match):
        global count

        ar = match.group(1)

        if ar in translations:

            count += 1

            fr = translations[ar].replace('"', '\\"')

            return f'{{% translate_text "{ar}" "{fr}" %}}'

        return match.group(0)

    new_text = pattern.sub(replace, text)

    if new_text != text:
        html.write_text(new_text, encoding="utf-8")
        print("✓", html)

print(f"\nتم استبدال {count} عبارة.")