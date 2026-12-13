import base64
import hashlib

# Эксперимент А (Base64)
text = "Учебный проект"
encoded = base64.b64encode(text.encode('utf-8')).decode('utf-8')
decoded = base64.b64decode(encoded).decode('utf-8')
print(f"Исходный текст: {text}")
print(f"Base64: {encoded}")
print(f"Расшифрованный: {decoded}")

# Эксперимент Б (SHA-256)
data = "Учебный текст".encode('utf-8')
hash1 = hashlib.sha256(data).hexdigest()
print(f"\nSHA-256 до изменения: {hash1}")
data2 = "Учебный Текст".encode('utf-8') # Изменили одну букву
hash2 = hashlib.sha256(data2).hexdigest()
print(f"SHA-256 после изменения: {hash2}")
print(f"Хеши совпадают? {hash1 == hash2}")