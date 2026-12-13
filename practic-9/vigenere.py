def _key_shifts(key):
    shifts = []
    for ch in key:
        if "a" <= ch <= "z":
            shifts.append(ord(ch) - ord("a"))
        elif "A" <= ch <= "Z":
            shifts.append(ord(ch) - ord("A"))
    return shifts


def _shift_char(ch, shift):
    shift = shift % 26
    if "a" <= ch <= "z":
        idx = (ord(ch) - ord("a") + shift) % 26
        return chr(ord("a") + idx)
    if "A" <= ch <= "Z":
        idx = (ord(ch) - ord("A") + shift) % 26
        return chr(ord("A") + idx)
    return ch


def vigenere_encrypt(text, key):
    shifts = _key_shifts(key)
    if not shifts:
        return text

    result = []
    k_idx = 0
    for ch in text:
        if "a" <= ch <= "z" or "A" <= ch <= "Z":
            s = shifts[k_idx % len(shifts)]
            result.append(_shift_char(ch, s))
            k_idx += 1
        else:
            result.append(ch)
    return "".join(result)


def vigenere_decrypt(text, key):
    shifts = _key_shifts(key)
    if not shifts:
        return text

    result = []
    k_idx = 0
    for ch in text:
        if "a" <= ch <= "z" or "A" <= ch <= "Z":
            s = shifts[k_idx % len(shifts)]
            result.append(_shift_char(ch, -s))
            k_idx += 1
        else:
            result.append(ch)
    return "".join(result)
