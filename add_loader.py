import os
import re

css = """
/* Loader CSS */
#loader-wrapper {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: var(--cream);
  z-index: 9999;
  display: flex;
  justify-content: center;
  align-items: center;
  transition: opacity 0.5s ease;
}

#wifi-loader {
  --background: #62abff;
  --front-color: var(--forest);
  --back-color: var(--border);
  --text-color: var(--forest);
  width: 64px;
  height: 64px;
  border-radius: 50px;
  position: relative;
  display: flex;
  justify-content: center;
  align-items: center;
}
[data-theme="dark"] #wifi-loader {
  --front-color: #d4c47a;
  --back-color: var(--border);
  --text-color: #e8eee9;
}

#wifi-loader svg {
  position: absolute;
  display: flex;
  justify-content: center;
  align-items: center;
}
#wifi-loader svg circle {
  position: absolute;
  fill: none;
  stroke-width: 6px;
  stroke-linecap: round;
  stroke-linejoin: round;
  transform: rotate(-100deg);
  transform-origin: center;
}
#wifi-loader svg circle.back { stroke: var(--back-color); }
#wifi-loader svg circle.front { stroke: var(--front-color); }
#wifi-loader svg.circle-outer { height: 86px; width: 86px; }
#wifi-loader svg.circle-outer circle { stroke-dasharray: 62.75 188.25; }
#wifi-loader svg.circle-outer circle.back { animation: circle-outer135 1.8s ease infinite 0.3s; }
#wifi-loader svg.circle-outer circle.front { animation: circle-outer135 1.8s ease infinite 0.15s; }
#wifi-loader svg.circle-middle { height: 60px; width: 60px; }
#wifi-loader svg.circle-middle circle { stroke-dasharray: 42.5 127.5; }
#wifi-loader svg.circle-middle circle.back { animation: circle-middle6123 1.8s ease infinite 0.25s; }
#wifi-loader svg.circle-middle circle.front { animation: circle-middle6123 1.8s ease infinite 0.1s; }
#wifi-loader svg.circle-inner { height: 34px; width: 34px; }
#wifi-loader svg.circle-inner circle { stroke-dasharray: 22 66; }
#wifi-loader svg.circle-inner circle.back { animation: circle-inner162 1.8s ease infinite 0.2s; }
#wifi-loader svg.circle-inner circle.front { animation: circle-inner162 1.8s ease infinite 0.05s; }

#wifi-loader .text {
  position: absolute;
  bottom: -40px;
  display: flex;
  justify-content: center;
  align-items: center;
  font-weight: 500;
  font-size: 14px;
  letter-spacing: 0.2px;
}
#wifi-loader .text::before, #wifi-loader .text::after { content: attr(data-text); }
#wifi-loader .text::before { color: var(--text-color); }
#wifi-loader .text::after {
  color: var(--front-color);
  animation: text-animation76 3.6s ease infinite;
  position: absolute;
  left: 0;
}

@keyframes circle-outer135 {
  0% { stroke-dashoffset: 25; }
  25% { stroke-dashoffset: 0; }
  65% { stroke-dashoffset: 301; }
  80% { stroke-dashoffset: 276; }
  100% { stroke-dashoffset: 276; }
}
@keyframes circle-middle6123 {
  0% { stroke-dashoffset: 17; }
  25% { stroke-dashoffset: 0; }
  65% { stroke-dashoffset: 204; }
  80% { stroke-dashoffset: 187; }
  100% { stroke-dashoffset: 187; }
}
@keyframes circle-inner162 {
  0% { stroke-dashoffset: 9; }
  25% { stroke-dashoffset: 0; }
  65% { stroke-dashoffset: 106; }
  80% { stroke-dashoffset: 97; }
  100% { stroke-dashoffset: 97; }
}
@keyframes text-animation76 {
  0% { clip-path: inset(0 100% 0 0); }
  50% { clip-path: inset(0); }
  100% { clip-path: inset(0 0 0 100%); }
}
"""

with open('kamli.css', 'r', encoding='utf-8') as f:
    css_content = f.read()
if '#wifi-loader' not in css_content:
    with open('kamli.css', 'a', encoding='utf-8') as f:
        f.write(css)

with open('kamli.js', 'r', encoding='utf-8') as f:
    js_content = f.read()

if 'loader-wrapper' not in js_content:
    js_addition = '''
window.addEventListener("load", () => {
    const loader = document.getElementById("loader-wrapper");
    if (loader) {
        loader.style.opacity = "0";
        setTimeout(() => loader.remove(), 500);
    }
});
'''
    with open('kamli.js', 'a', encoding='utf-8') as f:
        f.write(js_addition)

html_files = [f for f in os.listdir('.') if f.endswith('.html')]

loader_html = '''
    <div id="loader-wrapper">
        <div id="wifi-loader">
            <svg class="circle-outer" viewBox="0 0 86 86">
                <circle class="back" cx="43" cy="43" r="40"></circle>
                <circle class="front" cx="43" cy="43" r="40"></circle>
                <circle class="new" cx="43" cy="43" r="40"></circle>
            </svg>
            <svg class="circle-middle" viewBox="0 0 60 60">
                <circle class="back" cx="30" cy="30" r="27"></circle>
                <circle class="front" cx="30" cy="30" r="27"></circle>
            </svg>
            <svg class="circle-inner" viewBox="0 0 34 34">
                <circle class="back" cx="17" cy="17" r="14"></circle>
                <circle class="front" cx="17" cy="17" r="14"></circle>
            </svg>
            <div class="text" data-text="جاري التحميل"></div>
        </div>
    </div>'''

for file in html_files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    if 'id="loader-wrapper"' not in content:
        content = re.sub(r'(<body[^>]*>)', r'\g<1>' + loader_html, content, count=1)
        with open(file, 'w', encoding='utf-8') as f:
            f.write(content)

print("Done")
