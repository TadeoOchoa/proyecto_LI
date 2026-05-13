import os, glob
templates = glob.glob('app_motos_club/templates/**/*.html', recursive=True)
for f in templates:
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    if "'Old English Text MT', 'Pirata One', 'Old English', serif" in content:
        content = content.replace("'Old English Text MT', 'Pirata One', 'Old English', serif", "'OldeEnglish', 'Pirata One', 'Old English Text MT', serif")
        with open(f, 'w', encoding='utf-8') as file:
            file.write(content)
print("Done replacing font.")
