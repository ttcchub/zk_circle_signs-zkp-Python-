import random

# Упрощенная модель кольцевой подписи

def generate_key(module):
    """Генерирует "ключ" (здесь используем случайное число)"""
    return random.randint(1, module)


def sign(message, key, module, others_keys):
    """ "Подписывает" сообщение (очень упрощенно) """
    signature = (message + key) % module  # Простое сложение по модулю

    # Эмуляция части кольцевой подписи, которую делают другие участники
    for other_key in others_keys:
        signature_ = signature
        signature = (signature_ + other_key) % module
        print(f"Подписывание для ключа '{other_key}': ({signature_} + {other_key}) % {module} = {signature}")

    print(f"Результат для ключа '{key}': {signature}\n")
    return signature


def verify(message, signature, module, keys):
    """Проверяем подпись (очень упрощенно) """
    reconstructed_message = signature
    for key in keys:
        reconstructed_message_ = reconstructed_message
        reconstructed_message = (reconstructed_message_ - key) % module

    return reconstructed_message == message


# Пример использования
module = 546  # Модуль (должен быть большим простым числом в настоящей реализации)
num_members = 3

keys = [generate_key(module) for _ in range(num_members)]
message = 86

print(f"Ключи: {keys}")

# Подписание сообщения всеми участниками (упрощенная имитация)
signatures = [sign(message, keys[i], module, keys[:i] + keys[i + 1:]) for i in range(num_members)]
# В реальной кольцевой подписи, каждый участник подписывает часть общей подписи

print(f"\nПодписи: {signatures}\n")

# Проверка
all_verified = all(verify(message, sig, module, keys) for sig in signatures)  # Проверка каждого члена, все должны быть true

print(f"\nСообщение: {message}")
if all_verified:
    print("\nПодпись валидна (в упрощенной модели)")
else:
    print("\nПодпись не прошла валидацию")

message2 = 54
all_verified = all(verify(message2, sig, module, keys) for sig in signatures)  # Проверка каждого члена, все должны быть true

if all_verified:
    print("\nПодпись валидна (в упрощенной модели)")
else:
    print("\nПодпись не прошла валидацию")

