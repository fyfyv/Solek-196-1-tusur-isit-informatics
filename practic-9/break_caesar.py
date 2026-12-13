def caesar_shift(text, shift):
    result = ""
    shift = shift % 26

    for ch in text:
        if "a" <= ch <= "z":
            idx = (ord(ch) - ord("a") + shift) % 26
            result += chr(ord("a") + idx)
        elif "A" <= ch <= "Z":
            idx = (ord(ch) - ord("A") + shift) % 26
            result += chr(ord("A") + idx)
        else:
            result += ch

    return result


def break_caesar(ciphertext):
    common = "etaoinETAOIN"
    best_text = ciphertext
    best_score = -1

    for shift in range(26):
        candidate = caesar_shift(ciphertext, -shift)
        score = 0
        for ch in candidate:
            if ch in common:
                score += 1
        if score > best_score:
            best_score = score
            best_text = candidate

    return best_text
