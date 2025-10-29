import random

def generate_password(length):
    # Генерируем пароль из цифр (0-9)
    digits = "0123456789"
    password = "".join(random.choice(digits) for _ in range(length))
    return password

# Пример использования
length = int(input("Введите длину пароля: "))
print(f"Сгенерированный пароль: {generate_password(length)}")