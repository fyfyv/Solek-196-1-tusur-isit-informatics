def xor_cipher(data, key):
    if len(key) == 0:
        return data

    result = bytearray()
    for i in range(len(data)):
        k = key[i % len(key)]
        result.append(data[i] ^ k)

    return bytes(result)
