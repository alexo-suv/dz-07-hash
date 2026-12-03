# -*- coding: utf-8 -*-
"""
Домашнее задание: хеши.

Задание 1: класс HashTable (insert, search, delete).
Задание 2: метод resize с перераспределением всех элементов + тест.
Задание 3: простая хеш-функция (сумма ASCII-кодов символов).
Задание 4: словарь на основе хеш-функции (add, get).
"""


# ---------- Задание 1. Класс HashTable ----------

class HashTable:
    """
    Хеш-таблица на списке списков (метод цепочек).

    Каждая ячейка (bucket) хранит список пар (ключ, значение);
    коллизии (одинаковый индекс у разных ключей) решаются цепочками.

    Сложность (в среднем):
        insert, search, delete — O(1);
        в худшем случае (все ключи попали в один бакет) — O(n).
    """

    def __init__(self, size=10):
        self.size = size
        self.buckets = [[] for _ in range(size)]
        self.count = 0  # сколько элементов хранится

    def _string_hash(self, key):
        """Простая хеш-функция: сумма кодов символов строки."""
        return sum(ord(ch) for ch in str(key))

    def _hash(self, key):
        """Индекс бакета: хеш ключа по модулю размера таблицы."""
        return self._string_hash(key) % self.size

    def insert(self, key, value):
        """Вставка: если ключ уже есть — обновляем значение."""
        bucket = self.buckets[self._hash(key)]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)  # обновление существующего ключа
                return
        bucket.append((key, value))
        self.count += 1

    def search(self, key):
        """Поиск по ключу: возвращает значение или None, если ключа нет."""
        bucket = self.buckets[self._hash(key)]
        for k, v in bucket:
            if k == key:
                return v
        return None

    def delete(self, key):
        """Удаление по ключу; если ключа нет — KeyError."""
        bucket = self.buckets[self._hash(key)]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                del bucket[i]
                self.count -= 1
                return
        raise KeyError(f"Ключ {key!r} не найден")

    def __len__(self):
        return self.count


# ---------- Задание 2. Метод resize ----------

def _resize(self):
    """
    Удваивает размер таблицы и перераспределяет все элементы.

    Важно: индекс бакета зависит от размера таблицы, поэтому после
    удвоения нельзя просто скопировать старые бакеты — все ключи
    нужно захешировать заново по новому размеру.

    Сложность: O(n) — один проход по всем элементам.
    """
    old_buckets = self.buckets
    self.size *= 2
    self.buckets = [[] for _ in range(self.size)]
    for bucket in old_buckets:
        for key, value in bucket:
            self.buckets[self._hash(key)].append((key, value))

HashTable.resize = _resize  # добавляем метод в класс


# ---------- Задание 3. Простая хеш-функция ----------

def simple_hash(s):
    """
    Простая хеш-функция: сумма ASCII-кодов всех символов строки.

    Слабость: анаграммы дают одинаковый хеш — 'ab' и 'ba' оба дают
    97 + 98 = 195. Коллизии неизбежны, для учебной задачи это нормально:
    в HashTable они решаются цепочками внутри бакета.
    """
    return sum(ord(ch) for ch in s)


# ---------- Задание 4. Словарь на основе хеш-функции ----------

class SimpleDict:
    """
    Словарь: ключи — строки, значения — их хеш-значения (simple_hash).

    Методы:
        add(key) — добавить ключ в словарь (значение = его хеш);
        get(key) — вернуть хеш-значение по ключу или None, если ключа нет.

    Сложность в среднем: O(1).
    """

    def __init__(self, size=10):
        self.table = HashTable(size)

    def add(self, key):
        """Добавить ключ; значением становится его хеш-значение."""
        self.table.insert(key, simple_hash(key))

    def get(self, key):
        """Вернуть хеш-значение ключа или None, если ключа нет."""
        return self.table.search(key)


# ---------- Проверки всех заданий ----------

if __name__ == "__main__":
    # Задание 1: HashTable
    print("Задание 1. HashTable:")
    table = HashTable(size=5)
    table.insert("cat", "животное")
    table.insert("dog", "друг человека")
    table.insert("ab", 1)
    table.insert("ba", 2)   # тот же хеш, что у 'ab' — коллизия в одном бакете
    print("  search('cat') =", table.search("cat"))
    print("  search('dog') =", table.search("dog"))
    print("  search('ab') =", table.search("ab"), "| search('ba') =", table.search("ba"),
          "(анаграммы хранятся рядом без потерь)")
    print("  search('bird') =", table.search("bird"))
    table.insert("cat", "кот")   # обновление значения по существующему ключу
    print("  после insert('cat', 'кот'): search('cat') =", table.search("cat"))
    table.delete("dog")
    print("  после delete('dog'): search('dog') =", table.search("dog"))
    try:
        table.delete("dog")
    except KeyError as e:
        print("  повторный delete('dog') -> KeyError:", e)

    # Задание 2: resize
    print("\nЗадание 2. resize:")
    t = HashTable(size=5)
    for i in range(10):          # 10 элементов в таблицу размером 5
        t.insert(f"key{i}", i)
    print(f"  размер после 10 insert: {t.size} | элементов хранится: {len(t)}")
    before = {f"key{i}": i for i in range(10)}
    ok_before = all(t.search(k) == v for k, v in before.items())
    t.resize()
    print(f"  размер после resize: {t.size} | элементов хранится: {len(t)}")
    ok_after = all(t.search(k) == v for k, v in before.items())
    print("  все элементы на месте после resize:",
          ok_before and ok_after)
    occupied = sorted({t._hash(f"key{i}") for i in range(10)})
    print("  занятые бакеты:", occupied, f"(было 5 бакетов, стало {t.size})")

    # Задание 3: простая хеш-функция
    print("\nЗадание 3. simple_hash:")
    for s in ("abc", "hello", "ab", "ba"):
        print(f"  simple_hash({s!r}) = {simple_hash(s)}")
    print("  'ab' и 'ba' дают один хеш — коллизия, о которой говорилось выше")

    # Задание 4: словарь на хеш-функции
    print("\nЗадание 4. SimpleDict:")
    d = SimpleDict()
    for word in ("cat", "dog", "sun"):
        d.add(word)
    print("  get('cat') =", d.get("cat"), "| get('dog') =", d.get("dog"),
          "| get('sun') =", d.get("sun"))
    print("  get('bird') =", d.get("bird"), "(нет в словаре)")
    d.add("moon")
    print("  после add('moon'): get('moon') =", d.get("moon"))

    print("\nВсе проверки пройдены!")
