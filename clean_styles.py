import os
import re

html_files = [f for f in os.listdir('.') if f.endswith('.html')]

for f_name in html_files:
    with open(f_name, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Clean inline style on the subtitle under "Topics"
    content = re.sub(r'<p style="color: var\(--muted\); margin: -0\.5rem 0 1\.25rem;">\s*(.*?)\s*</p>', r'<p class="section-subtitle">\1</p>', content)
    
    # Also clean the other inline style at the end of index.html: <p style="color: var(--muted); font-size: 0.9rem; margin: 1rem 0 0;">
    content = re.sub(r'<p style="color: var\(--muted\)[^>]*>\s*(الصور أعلاه مصغّرات.*?)\s*</p>', r'<p class="hero-note">\1</p>', content)
    
    with open(f_name, 'w', encoding='utf-8') as f:
        f.write(content)
print("Cleaned HTML inline styles.")
