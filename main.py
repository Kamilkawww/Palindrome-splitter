from palindrome import find_palindrome_splits
def show_history(history: list[dict]) -> None:
    """Выводит историю запросов."""
    print("=" * 40)
    print(" ИСТОРИЯ ЗАПРОСОВ")
    print("=" * 40)
    if not history:
        print("История пуста.\n")
        return
    for idx, record in enumerate(history, start=1):
        print(f"{idx}. Строка: {record['input']!r}")
        print(f"   Разрезов: {record['cuts']}")
        print(f"   Подстроки: {' | '.join(record['parts'])}")
        print("-" * 40)
    print()
def main():
    print("========================================")
    print(" Приложение «Palindrome Splitter» v1.0")
    print(" Разработчик: Камаева К. Р. (Python 3.13)")
    print("========================================")
    print("Для выхода из программы введите: выход")
    print("Для просмотра истории введите: история")
    print("Для очистки истории введите: очистить\n")

    history = []  # <-- НОВОЕ: список для хранения истории запросов

    while True:
        try:
            # Считываем входную строку (без strip — сохраняем пробелы как символы)
            user_input = input("Введите строку для анализа: ")
        except (KeyboardInterrupt, EOFError):
            print("\nПрограмма завершена.")
            break
        # Проверка на команду выхода (strip только для распознавания команды)
        command = user_input.strip().lower()
        if command == 'выход':
            print("Завершение работы. До свидания!")
            break
        # НОВОЕ: просмотр истории
        if command == 'история':
            show_history(history)
            continue
        # НОВОЕ: очистка истории
        if command == 'очистить':
            history.clear()
            print("История очищена.\n")
            continue
        # Валидация: проверка на пустую строку
        if user_input == "":
            print("Ошибка: Вы ввели пустую строку! Пожалуйста, повторите ввод.\n")
            continue
        # Вычисление оптимального разбиения
        min_cuts, substrings = find_palindrome_splits(user_input)
        # НОВОЕ: сохраняем запрос в историю
        history.append({
            'input': user_input,
            'cuts': min_cuts,
            'parts': substrings,
        })
        # Вывод результатов
        print("-" * 40)
        print(f"Минимальное количество разрезов: {min_cuts}")
        print(f"Получившиеся подстроки: {' | '.join(substrings)}")
        print("-" * 40 + "\n")
if __name__ == "__main__":
    main()
