import os
import timeit

# --- Алгоритм Кнута-Морріса-Пратта ---
def kmp_search(text, pattern):
    def compute_lps(pattern):
        lps = [0] * len(pattern)
        length = 0
        i = 1
        while i < len(pattern):
            if pattern[i] == pattern[length]:
                length += 1
                lps[i] = length
                i += 1
            else:
                if length != 0:
                    length = lps[length - 1]
                else:
                    lps[i] = 0
                    i += 1
        return lps

    lps = compute_lps(pattern)
    i = j = 0
    while i < len(text):
        if text[i] == pattern[j]:
            i += 1
            j += 1
        if j == len(pattern):
            return i - j
        elif i < len(text) and text[i] != pattern[j]:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1
    return -1


# --- Алгоритм Боєра-Мура ---
def bm_search(text, pattern):
    m = len(pattern)
    n = len(text)
    if m == 0:
        return 0
    skip = {c: m for c in set(text)}
    for i in range(m - 1):
        skip[pattern[i]] = m - i - 1
    i = 0
    while i <= n - m:
        j = m - 1
        while j >= 0 and text[i + j] == pattern[j]:
            j -= 1
        if j < 0:
            return i
        i += skip.get(text[i + m - 1], m)
    return -1


# --- Алгоритм Рабіна-Карпа ---
def rk_search(text, pattern, prime=101):
    m = len(pattern)
    n = len(text)
    d = 256
    p = 0
    t = 0
    h = 1
    for i in range(m - 1):
        h = (h * d) % prime
    for i in range(m):
        p = (d * p + ord(pattern[i])) % prime
        t = (d * t + ord(text[i])) % prime
    for i in range(n - m + 1):
        if p == t and text[i:i+m] == pattern:
            return i
        if i < n - m:
            t = (d * (t - ord(text[i]) * h) + ord(text[i + m])) % prime
            if t < 0:
                t += prime
    return -1


# --- Створення папки та файлів ---
if not os.path.exists("files"):
    os.makedirs("files")

file1 = "files/article1.txt"
file2 = "files/article2.txt"

if not os.path.exists(file1):
    with open(file1, "w", encoding="utf-8") as f:
        f.write("Вставте сюди текст першої статті з ключовою фразою рекомендаційна система.\n")

if not os.path.exists(file2):
    with open(file2, "w", encoding="utf-8") as f:
        f.write("Вставте сюди текст другої статті з ключовою фразою рекомендаційна система.\n")

print("Файли готові! Можна редагувати їх у папці 'files'.")


# --- Зчитування текстів ---
with open(file1, "r", encoding="utf-8") as f:
    text1 = f.read()

with open(file2, "r", encoding="utf-8") as f:
    text2 = f.read()


# --- Підрядки для пошуку ---
pattern_exist = "рекомендаційна система"
pattern_fake = "вигаданий_рядок"

algorithms = {
    "KMP": kmp_search,
    "BM": bm_search,
    "RK": rk_search
}

results = []

# --- Вимірювання часу ---
for name, func in algorithms.items():
    for text_name, text in [("Стаття 1", text1), ("Стаття 2", text2)]:
        for pat_type, pat in [("існуючий", pattern_exist), ("вигаданий", pattern_fake)]:
            t = timeit.timeit(lambda: func(text, pat), number=10)
            results.append((name, text_name, pat_type, t))

# --- Вивід результатів ---
title = f"{'Алгоритм':<10} {'Стаття':<10} {'Підрядок':<25} {'Час (сек)'}"
print(title)
print("-" * len(title))
for result in results:
    print(f"{result[0]:<10} {result[1]:<10} {result[2]:<25} {result[3]:.6f}")

