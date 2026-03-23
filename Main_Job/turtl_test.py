import random

class VernamCipher:
    def __init__(self, key=None):
        self.key = key

    def generate_key(self, length):
        self.key = ''.join(random.choice('ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789') for _ in range(length))
        return self.key

    def encrypt(self, plaintext):
        if not self.key or len(self.key) < len(plaintext):
            raise ValueError("Key is not set or too short")
        encrypted_text = ""
        for p, k in zip(plaintext, self.key):
            if p.isalpha():
                shift_base = ord('A') if p.isupper() else ord('a')
                k_shift = ord(k.upper()) - ord('A')
                encrypted_text += chr((ord(p) - shift_base + k_shift) % 26 + shift_base)
            else:
                encrypted_text += p
        return encrypted_text

    def decrypt(self, ciphertext):
        if not self.key or len(self.key) < len(ciphertext):
            raise ValueError("Key is not set or too short")
        decrypted_text = ""
        for c, k in zip(ciphertext, self.key):
            if c.isalpha():
                shift_base = ord('A') if c.isupper() else ord('a')
                k_shift = ord(k.upper()) - ord('A')
                decrypted_text += chr((ord(c) - shift_base - k_shift) % 26 + shift_base)
            else:
                decrypted_text += c
        return decrypted_text

# Пример использования
vernam = VernamCipher()
key = vernam.generate_key(23)  # Генерация ключа длиной 13 символов
print(f"Generated Key: {key}")
encrypted = vernam.encrypt("Gusakov Roman")
decrypted = vernam.decrypt(encrypted)
print(f"Encrypted: {encrypted}")
print(f"Decrypted: {decrypted}")
