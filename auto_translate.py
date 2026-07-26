from deep_translator import GoogleTranslator

input_file = "translations.txt"
output_file = "translations_ready.txt"

translator = GoogleTranslator(source="ar", target="fr")

with open(input_file, "r", encoding="utf-8") as f:
    lines = [line.strip() for line in f if line.strip()]

translated = []

for i, text in enumerate(lines, 1):
    try:
        fr = translator.translate(text)
        translated.append(f"{text}|{fr}")
        print(f"[{i}/{len(lines)}] ✓ {text}")
    except Exception as e:
        translated.append(f"{text}|")
        print(f"[{i}/{len(lines)}] ✗ {text} -> {e}")

with open(output_file, "w", encoding="utf-8") as f:
    f.write("\n".join(translated))

print("\nتم إنشاء translations_ready.txt")