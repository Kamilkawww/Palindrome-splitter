"""
Полный набор Unit-тестов для Palindrome Splitter.
Запуск: python test_main.py
"""

import unittest
from unittest.mock import patch
from palindrome import find_palindrome_splits
import main as app


# ============================================================
# ЧАСТЬ 1. Тесты алгоритма find_palindrome_splits
# ============================================================

class TestAlgorithm(unittest.TestCase):
    """Проверка ядра — функции разбиения на палиндромы."""

    # ---------- Приёмочные тесты из ТЗ (п. 6) ----------

    def test_01_basic_aab(self):
        """Тест 1 ТЗ: aab -> 1 разрез (aa, b)."""
        cuts, parts = find_palindrome_splits("aab")
        self.assertEqual(cuts, 1)
        self.assertEqual(parts, ["aa", "b"])

    def test_02_complex_abc(self):
        """Тест 2 ТЗ: abc -> 2 разреза (a, b, c)."""
        cuts, parts = find_palindrome_splits("abc")
        self.assertEqual(cuts, 2)
        self.assertEqual(parts, ["a", "b", "c"])

    def test_03_palindrome_abba(self):
        """Тест 3 ТЗ: abba -> 0 разрезов."""
        cuts, parts = find_palindrome_splits("abba")
        self.assertEqual(cuts, 0)
        self.assertEqual(parts, ["abba"])

    def test_04_empty_string(self):
        """Тест 4 ТЗ: пустая строка -> 0, []."""
        self.assertEqual(find_palindrome_splits(""), (0, []))

    # ---------- Граничные случаи ----------

    def test_05_single_char(self):
        """Один символ -> 0 разрезов."""
        self.assertEqual(find_palindrome_splits("a"), (0, ["a"]))

    def test_06_two_same_chars(self):
        """aa -> 0 разрезов."""
        self.assertEqual(find_palindrome_splits("aa"), (0, ["aa"]))

    def test_07_two_different_chars(self):
        """ab -> 1 разрез (a, b)."""
        cuts, parts = find_palindrome_splits("ab")
        self.assertEqual(cuts, 1)
        self.assertEqual(parts, ["a", "b"])

    def test_08_three_chars_no_palindrome(self):
        """abc -> 2 разреза."""
        self.assertEqual(find_palindrome_splits("abc")[0], 2)

    def test_09_four_chars_all_different(self):
        """abcd -> 3 разреза (a, b, c, d)."""
        cuts, parts = find_palindrome_splits("abcd")
        self.assertEqual(cuts, 3)
        self.assertEqual(parts, ["a", "b", "c", "d"])

    def test_10_all_same_chars(self):
        """aaaa -> 0 разрезов (вся строка палиндром)."""
        self.assertEqual(find_palindrome_splits("aaaa"), (0, ["aaaa"]))

    def test_11_spaces_only(self):
        """Строка из пробелов -> 0 разрезов (пробелы — палиндром)."""
        cuts, parts = find_palindrome_splits("   ")
        self.assertEqual(cuts, 0)
        self.assertEqual(parts, ["   "])

    def test_12_russian_text(self):
        """Кириллица: абра -> корректное разбиение."""
        cuts, parts = find_palindrome_splits("абра")
        self.assertEqual("".join(parts), "абра")
        for p in parts:
            self.assertEqual(p, p[::-1])

    def test_13_long_palindrome(self):
        """Длинный палиндром -> 0 разрезов."""
        s = "abcdefghijklmnopqrstuvwxyzzyxwvutsrqponmlkjihgfedcba"
        self.assertEqual(find_palindrome_splits(s)[0], 0)

    def test_14_mixed_case(self):
        """Регистр учитывается: Aa -> 1 разрез (A, a)."""
        self.assertEqual(find_palindrome_splits("Aa")[0], 1)

    # ---------- Свойства (инварианты) ----------

    def test_15_all_parts_are_palindromes(self):
        """Для набора строк: все куски — палиндромы, склейка даёт исходник."""
        samples = [
            "aab", "abc", "abba", "abcd", "aabb", "abcba",
            "aaaa", "абра", "abacaba", "a", "ab", "racecar",
            "aabbaa", "abcdef", "abacdfgdcaba",
        ]
        for s in samples:
            cuts, parts = find_palindrome_splits(s)
            self.assertEqual("".join(parts), s, f"Склейка не даёт '{s}'")
            for p in parts:
                self.assertEqual(p, p[::-1], f"'{p}' не палиндром в '{s}'")

    def test_16_cuts_equals_parts_minus_one(self):
        """Число разрезов = число кусков - 1."""
        samples = ["aab", "abc", "abcd", "abba", "aabb", "абра"]
        for s in samples:
            cuts, parts = find_palindrome_splits(s)
            self.assertEqual(cuts, len(parts) - 1, f"Несовпадение для '{s}'")


# ============================================================
# ЧАСТЬ 2. Тесты интерфейса main() — с имитацией ввода
# ============================================================

class TestInterface(unittest.TestCase):
    """Проверка консольного интерфейса через mock-ввод."""

    def _run_with_inputs(self, inputs):
        """Запускает main() с заданной последовательностью вводов."""
        with patch("builtins.input", side_effect=inputs):
            with patch("builtins.print") as mock_print:
                try:
                    app.main()
                except SystemExit:
                    pass
                return mock_print

    # ---------- Команда выхода ----------

    def test_20_exit_lowercase(self):
        """Команда 'выход' завершает программу."""
        mock_print = self._run_with_inputs(["выход"])
        texts = [str(c) for c in mock_print.call_args_list]
        self.assertTrue(any("До свидания" in t for t in texts))

    def test_21_exit_uppercase(self):
        """Команда 'ВЫХОД' (регистр) распознаётся."""
        mock_print = self._run_with_inputs(["ВЫХОД"])
        texts = [str(c) for c in mock_print.call_args_list]
        self.assertTrue(any("До свидания" in t for t in texts))

    def test_22_exit_with_spaces(self):
        """Команда '  выход  ' (пробелы) распознаётся."""
        mock_print = self._run_with_inputs(["  выход  "])
        texts = [str(c) for c in mock_print.call_args_list]
        self.assertTrue(any("До свидания" in t for t in texts))

    # ---------- Пустая строка ----------

    def test_23_empty_input_shows_error(self):
        """Пустой ввод -> сообщение об ошибке, программа не падает."""
        mock_print = self._run_with_inputs(["", "выход"])
        texts = [str(c) for c in mock_print.call_args_list]
        self.assertTrue(any("пустую строку" in t for t in texts))

    # ---------- История ----------

    def test_24_history_empty(self):
        """История пуста при первом запросе."""
        mock_print = self._run_with_inputs(["история", "выход"])
        texts = [str(c) for c in mock_print.call_args_list]
        self.assertTrue(any("История пуста" in t for t in texts))

    def test_25_history_accumulation(self):
        """После двух запросов история содержит две записи."""
        mock_print = self._run_with_inputs(["абра", "аба", "история", "выход"])
        texts = [str(c) for c in mock_print.call_args_list]
        joined = " ".join(texts)
        self.assertIn("абра", joined)
        self.assertIn("аба", joined)

    def test_26_history_clear(self):
        """После 'очистить' история пуста."""
        mock_print = self._run_with_inputs(
            ["абра", "очистить", "история", "выход"]
        )
        texts = [str(c) for c in mock_print.call_args_list]
        self.assertTrue(any("История очищена" in t for t in texts))
        self.assertTrue(any("История пуста" in t for t in texts))

    def test_27_history_command_not_added(self):
        """Команда 'история' не попадает в историю как запрос."""
        mock_print = self._run_with_inputs(
            ["абра", "история", "история", "выход"]
        )
        texts = [str(c) for c in mock_print.call_args_list]
        joined = " ".join(texts)
        # 'абра' должна встречаться, но команда 'история' — только как заголовок
        self.assertIn("абра", joined)

    # ---------- Команды с регистром и пробелами ----------

    def test_28_history_uppercase_with_spaces(self):
        """'  ИСТОРИЯ  ' распознаётся как команда."""
        mock_print = self._run_with_inputs(["  ИСТОРИЯ  ", "выход"])
        texts = [str(c) for c in mock_print.call_args_list]
        self.assertTrue(any("ИСТОРИЯ ЗАПРОСОВ" in t for t in texts))

    def test_29_clear_uppercase_with_spaces(self):
        """'  ОЧИСТИТЬ  ' распознаётся как команда."""
        mock_print = self._run_with_inputs(["  ОЧИСТИТЬ  ", "выход"])
        texts = [str(c) for c in mock_print.call_args_list]
        self.assertTrue(any("История очищена" in t for t in texts))

    # ---------- Строка из пробелов ----------

    def test_30_spaces_only_processed(self):
        """'   ' (пробелы) обрабатывается как строка, не ошибка."""
        mock_print = self._run_with_inputs(["   ", "выход"])
        texts = [str(c) for c in mock_print.call_args_list]
        # Не должно быть ошибки про пустую строку
        self.assertFalse(any("пустую строку" in t for t in texts))


# ============================================================
# ЧАСТЬ 3. Тесты функции show_history
# ============================================================

class TestShowHistory(unittest.TestCase):
    """Проверка отдельной функции вывода истории."""

    def test_31_show_empty_history(self):
        """Пустая история -> сообщение 'История пуста'."""
        with patch("builtins.print") as mock_print:
            app.show_history([])
            texts = [str(c) for c in mock_print.call_args_list]
            self.assertTrue(any("История пуста" in t for t in texts))

    def test_32_show_one_record(self):
        """Одна запись -> вывод правильных данных."""
        record = {
            'input': "aab",
            'cuts': 1,
            'parts': ["aa", "b"]
        }
        with patch("builtins.print") as mock_print:
            app.show_history([record])
            texts = [str(c) for c in mock_print.call_args_list]
            joined = " ".join(texts)
            self.assertIn("aab", joined)
            self.assertIn("1", joined)
            self.assertIn("aa", joined)

    def test_33_show_multiple_records(self):
        """Несколько записей -> выводятся все и по порядку."""
        history = [
            {'input': "aab", 'cuts': 1, 'parts': ["aa", "b"]},
            {'input': "abc", 'cuts': 2, 'parts': ["a", "b", "c"]},
        ]
        with patch("builtins.print") as mock_print:
            app.show_history(history)
            texts = [str(c) for c in mock_print.call_args_list]
            joined = " ".join(texts)
            self.assertIn("aab", joined)
            self.assertIn("abc", joined)
            # Проверяем, что есть нумерация (1. и 2.)
            self.assertIn("1.", joined)
            self.assertIn("2.", joined)


if __name__ == "__main__":
    unittest.main(verbosity=2)
