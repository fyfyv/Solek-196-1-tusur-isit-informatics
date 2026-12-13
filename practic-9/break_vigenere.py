def _shift_char(ch, shift):
    shift = shift % 26
    if "a" <= ch <= "z":
        idx = (ord(ch) - ord("a") + shift) % 26
        return chr(ord("a") + idx)
    if "A" <= ch <= "Z":
        idx = (ord(ch) - ord("A") + shift) % 26
        return chr(ord("A") + idx)
    return ch


def _best_shift(column_text):
    common = "etaoinETAOIN"
    best_shift = 0
    best_score = -1

    for shift in range(26):
        score = 0
        for ch in column_text:
            decrypted = _shift_char(ch, -shift)
            if decrypted in common:
                score += 1
        if score > best_score:
            best_score = score
            best_shift = shift

    return best_shift


def break_vigenere(ciphertext, key_length):
    if key_length <= 0 or not ciphertext:
        return ciphertext

    # 1. Собираем буквы по колонкам, считая индекс только по буквам
    columns = [""] * key_length
    letter_idx = 0
    for ch in ciphertext:
        if "a" <= ch <= "z" or "A" <= ch <= "Z":
            columns[letter_idx % key_length] += ch
            letter_idx += 1

    # 2. Для каждой колонки подбираем сдвиг Цезаря частотным анализом
    shifts = []
    for col in columns:
        shifts.append(_best_shift(col))

    # 3. Расшифровываем текст с тем же счётчиком букв, пробелы и знаки не трогаем
    result = []
    letter_idx = 0
    for ch in ciphertext:
        if "a" <= ch <= "z" or "A" <= ch <= "Z":
            s = shifts[letter_idx % key_length]
            result.append(_shift_char(ch, -s))
            letter_idx += 1
        else:
            result.append(ch)

    return "".join(result)
