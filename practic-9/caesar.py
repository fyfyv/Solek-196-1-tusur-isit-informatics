def caesar(text, shift):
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
