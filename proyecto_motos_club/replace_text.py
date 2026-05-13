import os, glob
templates = glob.glob('app_motos_club/templates/**/*.html', recursive=True)
for f in templates:
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    if 'Rocky Point Riders MC' in content:
        content = content.replace('Rocky Point Riders MC', 'Rocky Point Riders')
        with open(f, 'w', encoding='utf-8') as file:
            file.write(content)
print("Done replacing text.")
