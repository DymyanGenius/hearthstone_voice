import re
c = open('hearthstone_player.html', encoding='utf-8').read()
scripts = re.findall(r'<script>(.*?)</script>', c, re.DOTALL)
print(f'{len(scripts)} script blocks')
for i, s in enumerate(scripts):
    print(f'  Block {i+1}: {len(s)} chars')
    # look for obvious breaks
    if 'AC.fi\n' in s or 'AC.fi\r' in s:
        print('    WARNING: broken AC.find!')
