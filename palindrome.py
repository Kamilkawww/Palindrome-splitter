def find_palindrome_splits(s: str) -> tuple[int, list[str]]:
    n = len(s)
    if n == 0:
        return 0, []
    # Шаг 1: Создаем матрицу палиндромов
    # is_pal[i][j] будет True, если подстрока s[i:j+1] является палиндромом
    is_pal = [[False] * n for _ in range(n)]
    for i in range(n):
        is_pal[i][i] = True

    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            if length == 2:
                is_pal[i][j] = (s[i] == s[j])
            else:
                is_pal[i][j] = (s[i] == s[j]) and is_pal[i + 1][j - 1]
    # Шаг 2: Ищем минимальное количество разрезов
    # cuts[i] — минимальное количество разрезов для подстроки s[0:i+1]
    cuts = [0] * n
    # Массив для восстановления самого пути разбиения
    parent = [-1] * n
    for i in range(n):
        if is_pal[0][i]:
            cuts[i] = 0
            parent[i] = -1
        else:
            min_cuts = i  # Максимально возможное число разрезов
            best_j = i - 1  # ИСПРАВЛЕНО: кусок s[i:i+1] — всегда палиндром,
                            # значит это заведомо валидный запасной вариант.
                            # Было best_j = 0 — давало "мусорный" кусок s[1:i+1].
            for j in range(i):
                if is_pal[j + 1][i] and cuts[j] + 1 < min_cuts:
                    min_cuts = cuts[j] + 1
                    best_j = j
            cuts[i] = min_cuts
            parent[i] = best_j

    # Шаг 3: Восстановление подстрок по сохраненным индексам
    parts = []
    curr = n - 1
    while curr != -1:
        prev = parent[curr]
        parts.append(s[prev + 1 : curr + 1])
        curr = prev
    parts.reverse()
    return cuts[n - 1], parts
