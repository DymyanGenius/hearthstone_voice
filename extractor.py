"""
Hearthstone Sound Extractor
Извлекает .wav файлы из папки с игрой Hearthstone.
Использование: python extractor.py
"""
import os, sys, shutil, json, re

def find_hs_sound_dirs(base_path):
    """Ищет папки со звуками в директории игры."""
    found = []
    patterns = ['sounds', 'audio', 'vo', 'sound']
    for root, dirs, files in os.walk(base_path):
        # Ограничиваем глубину поиска
        depth = root.replace(base_path, '').count(os.sep)
        if depth > 6:
            dirs.clear()
            continue
        wav_count = sum(1 for f in files if f.lower().endswith('.wav'))
        if wav_count > 10:
            found.append((root, wav_count))
    return found

def copy_wav_files(src_dir, dst_dir, existing):
    """Копирует .wav файлы, пропуская уже существующие."""
    copied = 0
    skipped = 0
    os.makedirs(dst_dir, exist_ok=True)
    for root, _, files in os.walk(src_dir):
        for f in files:
            if not f.lower().endswith('.wav'):
                continue
            name = f.lower()
            if name in existing:
                skipped += 1
                continue
            src = os.path.join(root, f)
            dst = os.path.join(dst_dir, name)
            try:
                shutil.copy2(src, dst)
                copied += 1
                if copied % 100 == 0:
                    print(f"  Скопировано: {copied}...", end='\r')
            except Exception as e:
                print(f"  Ошибка копирования {f}: {e}")
    return copied, skipped

def update_sound_index(sound_dir, index_path):
    files = sorted(f for f in os.listdir(sound_dir) if f.endswith('.wav'))
    with open(index_path, 'w', encoding='utf-8') as fp:
        json.dump(files, fp, ensure_ascii=False)
    return len(files)

def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    sound_dir  = os.path.join(script_dir, 'sound_files')
    index_path = os.path.join(script_dir, 'sound_index.json')

    print("=" * 60)
    print("  HEARTHSTONE SOUND EXTRACTOR")
    print("=" * 60)
    print()

    # Получаем путь к игре
    default_paths = [
        r"C:\Program Files (x86)\Hearthstone",
        r"C:\Program Files\Hearthstone",
        r"D:\Games\Hearthstone",
        r"D:\Hearthstone",
    ]
    suggested = next((p for p in default_paths if os.path.exists(p)), None)

    if suggested:
        print(f"Найден возможный путь к игре: {suggested}")
        ans = input("Использовать этот путь? (y/n): ").strip().lower()
        if ans == 'y':
            hs_path = suggested
        else:
            hs_path = input("Введите путь к папке Hearthstone: ").strip().strip('"')
    else:
        hs_path = input("Введите путь к папке Hearthstone: ").strip().strip('"')

    if not os.path.exists(hs_path):
        print(f"Ошибка: папка не найдена: {hs_path}")
        input("Нажмите Enter для выхода...")
        sys.exit(1)

    print(f"\nПоиск звуковых файлов в: {hs_path}")
    print("Это может занять несколько секунд...")

    sound_dirs = find_hs_sound_dirs(hs_path)

    if not sound_dirs:
        print("Звуковые папки не найдены. Проверьте путь к игре.")
        input("Нажмите Enter для выхода...")
        sys.exit(1)

    print(f"\nНайдено папок со звуками: {len(sound_dirs)}")
    for d, cnt in sound_dirs[:10]:
        rel = os.path.relpath(d, hs_path)
        print(f"  {rel}  ({cnt} файлов)")
    if len(sound_dirs) > 10:
        print(f"  ... и ещё {len(sound_dirs)-10} папок")

    print()
    ans = input("Начать извлечение? (y/n): ").strip().lower()
    if ans != 'y':
        print("Отменено.")
        sys.exit(0)

    # Загружаем список уже существующих файлов
    existing = set()
    if os.path.exists(sound_dir):
        existing = set(f.lower() for f in os.listdir(sound_dir) if f.endswith('.wav'))
    print(f"\nУже есть файлов: {len(existing)}")

    total_copied = 0
    total_skipped = 0
    for src, cnt in sound_dirs:
        rel = os.path.relpath(src, hs_path)
        print(f"\nОбработка: {rel}")
        c, s = copy_wav_files(src, sound_dir, existing)
        # Обновляем existing после каждой папки
        existing = set(f.lower() for f in os.listdir(sound_dir) if f.endswith('.wav'))
        total_copied += c
        total_skipped += s
        print(f"  Скопировано: {c}, пропущено (уже есть): {s}")

    print(f"\nИтого скопировано: {total_copied} новых файлов")
    print(f"Пропущено (уже существуют): {total_skipped}")

    print("\nОбновление индекса звуков...")
    total = update_sound_index(sound_dir, index_path)
    print(f"sound_index.json обновлён: {total} файлов")

    print("\nГотово! Теперь запустите start_server.py")
    input("Нажмите Enter для выхода...")

if __name__ == '__main__':
    main()
