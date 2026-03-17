"""
Hearthstone Card Image Downloader
Скачивает недостающие картинки карт с hearthstonejson.com / art.hearthstonejson.com
Использование: python downloader.py
"""
import os, json, urllib.request, urllib.error, time, sys

SCRIPT_DIR  = os.path.dirname(os.path.abspath(__file__))
CARDS_JSON  = os.path.join(SCRIPT_DIR, 'cards.collectible.json')
HERO_DIR    = os.path.join(SCRIPT_DIR, 'cards_images', 'heroes')
MINION_DIR  = os.path.join(SCRIPT_DIR, 'cards_images', 'minions')

# Источники изображений (пробуем по порядку)
IMG_SOURCES = [
    "https://art.hearthstonejson.com/v1/render/latest/ruRU/256x/{id}.png",
    "https://art.hearthstonejson.com/v1/render/latest/enUS/256x/{id}.png",
    "https://art.hearthstonejson.com/v1/orig/{id}.png",
]

def get_existing(folder):
    if not os.path.exists(folder):
        return set()
    return set(f[:-4].upper() for f in os.listdir(folder) if f.endswith('.png'))

def download_image(card_id, dst_path):
    for url_tpl in IMG_SOURCES:
        url = url_tpl.format(id=card_id)
        try:
            req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req, timeout=10) as resp:
                data = resp.read()
            if len(data) > 1000:  # минимальный размер валидного PNG
                with open(dst_path, 'wb') as f:
                    f.write(data)
                return True
        except Exception:
            continue
    return False

def main():
    print("=" * 60)
    print("  HEARTHSTONE CARD IMAGE DOWNLOADER")
    print("=" * 60)
    print()

    if not os.path.exists(CARDS_JSON):
        print(f"Ошибка: не найден {CARDS_JSON}")
        input("Нажмите Enter для выхода...")
        sys.exit(1)

    with open(CARDS_JSON, encoding='utf-8') as f:
        cards = json.load(f)

    os.makedirs(HERO_DIR, exist_ok=True)
    os.makedirs(MINION_DIR, exist_ok=True)

    existing_heroes  = get_existing(HERO_DIR)
    existing_minions = get_existing(MINION_DIR)

    # Определяем что нужно скачать
    to_download = []
    for card in cards:
        cid = card.get('id', '')
        if not cid:
            continue
        is_hero = card.get('type') == 'HERO'
        folder  = HERO_DIR if is_hero else MINION_DIR
        existing = existing_heroes if is_hero else existing_minions
        if cid.upper() not in existing:
            to_download.append((cid, folder, is_hero))

    print(f"Всего карт в базе: {len(cards)}")
    print(f"Уже скачано героев: {len(existing_heroes)}")
    print(f"Уже скачано существ/заклинаний: {len(existing_minions)}")
    print(f"Нужно скачать: {len(to_download)}")

    if not to_download:
        print("\nВсе картинки уже есть!")
        input("Нажмите Enter для выхода...")
        return

    print()
    ans = input("Начать скачивание? (y/n): ").strip().lower()
    if ans != 'y':
        print("Отменено.")
        sys.exit(0)

    print()
    ok = 0
    fail = 0
    for i, (cid, folder, is_hero) in enumerate(to_download, 1):
        dst = os.path.join(folder, cid + '.png')
        success = download_image(cid, dst)
        if success:
            ok += 1
        else:
            fail += 1
        # Прогресс
        pct = i * 100 // len(to_download)
        bar = '#' * (pct // 5) + '.' * (20 - pct // 5)
        print(f"\r[{bar}] {pct}%  OK:{ok} Fail:{fail}  {cid[:20]:<20}", end='', flush=True)
        time.sleep(0.05)  # небольшая задержка чтобы не перегружать сервер

    print(f"\n\nГотово! Скачано: {ok}, не найдено: {fail}")
    input("Нажмите Enter для выхода...")

if __name__ == '__main__':
    main()
