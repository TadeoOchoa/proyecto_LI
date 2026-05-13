import os, glob
templates = glob.glob('templates/app_motos_club/**/*.html', recursive=True)
for f in templates:
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    content = content.replace("'Cinzel', serif", "'OldeEnglish', 'Pirata One', serif")
    content = content.replace("font-family: 'Cinzel'", "font-family: 'OldeEnglish', 'Pirata One', serif")
    with open(f, 'w', encoding='utf-8') as file:
        file.write(content)
print('Replaced Cinzel with OldeEnglish')
