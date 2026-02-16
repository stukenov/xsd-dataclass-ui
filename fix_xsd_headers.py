import os

def clean_xsd_headers(folder):
    for root, _, files in os.walk(folder):
        for filename in files:
            if filename.endswith('.xsd'):
                filepath = os.path.join(root, filename)
                with open(filepath, 'r', encoding='utf-8') as file:
                    lines = file.readlines()

                # Удалить пустые и пробельные строки в начале
                cleaned_lines = [line for line in lines if line.strip()]
                if not cleaned_lines:
                    continue

                if not cleaned_lines[0].strip().startswith('<?xml'):
                    print(f'⚠️  {filepath}: первая строка не <?xml ...>')
                else:
                    # Всё норм — сохраняем без пустых строк
                    with open(filepath, 'w', encoding='utf-8') as file:
                        file.writelines(cleaned_lines)
                        print(f'✅  {filepath} очищен.')

if __name__ == "__main__":
    import sys

    folder = sys.argv[1] if len(sys.argv) > 1 else "."
    print(f"🔍 Проверка .xsd файлов в папке: {os.path.abspath(folder)}")
    clean_xsd_headers(folder)
