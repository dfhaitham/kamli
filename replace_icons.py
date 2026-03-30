import os

replacements = [
    ('💒', 'https://images.unsplash.com/photo-1515934751635-c81c6bc9a2d8?w=200&h=200&fit=crop'),
    ('📜', 'https://images.unsplash.com/photo-1601142634808-3abacbbf3eb3?w=200&h=200&fit=crop'),
    ('🤲', 'https://images.unsplash.com/photo-1532629345422-7515f3d16bb0?w=200&h=200&fit=crop'),
    ('⚖️', 'https://images.unsplash.com/photo-1589829085413-56de8ae18c73?w=200&h=200&fit=crop'),
    ('📿', 'https://images.unsplash.com/photo-1532264523420-881a47db012d?w=200&h=200&fit=crop'),
    ('💬', 'https://images.unsplash.com/photo-1512053153549-361fa3fc31b8?w=200&h=200&fit=crop'),
    ('🌙', 'https://images.unsplash.com/photo-1558066661-0d32bb3dafe5?w=200&h=200&fit=crop'),
    ('🕌', 'https://images.unsplash.com/photo-1564769665-c393bc3df4bd?w=200&h=200&fit=crop'),
    ('📊', 'https://images.unsplash.com/photo-1554224155-8d04cb21cd6c?w=200&h=200&fit=crop')
]

with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

for emoji, img_url in replacements:
    old = f'<span class="topic-card-icon" aria-hidden="true">{emoji}</span>'
    new = f'<img class="topic-card-icon-img" src="{img_url}" alt="">'
    text = text.replace(old, new)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(text)

css_patch = """
/* Topic Card Small Image Fix */
img.topic-card-icon-img {
  width: 80px;
  height: 80px;
  object-fit: cover;
  border-radius: 50%;
  box-shadow: 0 8px 24px rgba(0,0,0,0.15);
  border: 4px solid var(--surface);
  position: relative;
  top: -45px;
  margin-bottom: -30px;
  transition: transform 0.5s cubic-bezier(0.165, 0.84, 0.44, 1), box-shadow 0.3s;
  z-index: 10;
  display: block;
  background: var(--surface);
}
.topic-card:hover img.topic-card-icon-img {
  transform: rotate(5deg) scale(1.15);
  box-shadow: 0 12px 30px rgba(15, 81, 50, 0.25);
}
[data-theme="dark"] img.topic-card-icon-img {
  border-color: #1e293b;
}
"""

with open('kamli.css', 'r', encoding='utf-8') as f:
    css = f.read()
if 'img.topic-card-icon-img' not in css:
    with open('kamli.css', 'a', encoding='utf-8') as f:
        f.write(css_patch)

print("Icons replaced with images!")
