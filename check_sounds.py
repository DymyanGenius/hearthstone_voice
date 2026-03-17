import json
with open('sound_index.json') as f:
    sounds = json.load(f)

hero_sounds = [s for s in sounds if 'hero_01' in s.lower() or 'ex1_323' in s.lower()]
print('Hero sounds:')
for s in hero_sounds[:10]: print(' ', s)

minion_sounds = [s for s in sounds if 'annoyo' in s.lower()]
print('Minion sounds:')
for s in minion_sounds[:10]: print(' ', s)

# Check how hero IDs appear in filenames
vo_sounds = [s for s in sounds if s.startswith('vo_')]
print('VO sounds sample:')
for s in vo_sounds[:15]: print(' ', s)
