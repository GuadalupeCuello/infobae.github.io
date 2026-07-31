import xml.etree.ElementTree as ET
import re

svg_file = r'c:\Users\juany\Downloads\fotos\Desktop - 1.svg'
with open(svg_file, 'r', encoding='utf-8') as f:
    content = f.read()

images = re.findall(r'<image[^>]+href="([^"]+)"[^>]*x="([^"]+)"[^>]*y="([^"]+)"[^>]*width="([^"]+)"[^>]*height="([^"]+)"', content)
print('Images:')
for img in images:
    print(f'href={img[0][:30]}... x={img[1]} y={img[2]} width={img[3]} height={img[4]}')

texts = re.findall(r'<text[^>]*x="([^"]+)"[^>]*y="([^"]+)"[^>]*>(.*?)</text>', content)
print('\nTexts:')
for t in texts:
    print(f'x={t[0]} y={t[1]} text={t[2][:50]}')
