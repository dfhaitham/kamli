import os

def remove_between(text, start_str, end_str):
    start = text.find(start_str)
    if start == -1: return text
    end = text.find(end_str, start)
    if end == -1: return text
    
    # remove leading whitespace before start_str
    prev_newline = text.rfind('\n', 0, start)
    if prev_newline != -1 and text[prev_newline:start].strip() == '':
        start = prev_newline
        
    return text[:start] + text[end + len(end_str):]

loader_start = '<div id="loader-wrapper">'
loader_end = '<div class="text" data-text="جاري التحميل"></div>\n        </div>\n    </div>'

for f_name in [f for f in os.listdir('.') if f.endswith('.html')]:
    with open(f_name, 'r', encoding='utf-8') as f:
        data = f.read()
    if loader_start in data:
        data = remove_between(data, loader_start, loader_end)
        with open(f_name, 'w', encoding='utf-8') as f:
            f.write(data)

with open('kamli.css', 'r', encoding='utf-8') as f:
    css = f.read()
if '/* Loader CSS */' in css:
    with open('kamli.css', 'w', encoding='utf-8') as f:
        f.write(css[:css.find('/* Loader CSS */')].rstrip() + '\n')

with open('kamli.js', 'r', encoding='utf-8') as f:
    js = f.read()
if 'function hideLoader()' in js:
    with open('kamli.js', 'w', encoding='utf-8') as f:
        f.write(js[:js.find('function hideLoader()')].rstrip() + '\n')

print("Done")
