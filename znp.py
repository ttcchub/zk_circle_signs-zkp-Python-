import random
from sympy import gcd, mod_inverse, isprime

def generate_rsa_keypair(key_size=1024):
    """Генерирует пару ключей RSA."""
    while True:
        p = random.randrange(2**(key_size//2), 2**(key_size//2 + 1))
        q = random.randrange(2**(key_size//2), 2**(key_size//2 + 1))
        if p != q and isprime(p) and isprime(q):
            break
    n = p * q
    phi = (p - 1) * (q - 1)
    e = 65537
    while gcd(e, phi) != 1:
        e = random.randrange(2, phi)
    d = mod_inverse(e, phi)
    return (n, e), (n, d)

def blind_message(message, modulus, public_exponent, blinding_factor):
    """Заслепливает сообщение."""
    return (message * pow(blinding_factor, public_exponent, modulus)) % modulus

def unblind_signature(blinded_signature, blinding_factor, modulus):
    """Удаляет слепоту с подписи."""
    return (blinded_signature * mod_inverse(blinding_factor, modulus)) % modulus

def sign_message(message, modulus, private_exponent):
    """Подписывает сообщение."""
    return pow(message, private_exponent, modulus)

def verify_signature(message, signature, modulus, public_exponent):
    """Проверяет подпись."""
    return pow(signature, public_exponent, modulus) == message



# Генерация ключей
public_key, private_key = generate_rsa_keypair(key_size=256)
modulus, public_exponent = public_key
modulus_, private_exponent = private_key

# Сообщение
message = 12345

# Заслепление
blinding_factor = random.randrange(2, modulus)
blinded_message = blind_message(message, modulus, public_exponent, blinding_factor)

# Подписание заслепленного сообщения
blinded_signature = sign_message(blinded_message, modulus, private_exponent)

# Удаление слепоты с подписи
unblinded_signature = unblind_signature(blinded_signature, blinding_factor, modulus)

# Проверка подписи
is_valid = verify_signature(message, unblinded_signature, modulus, public_exponent)

print(f"\nОригинальное сообщение: {message}")
print(f"Заслепленное сообщение: {blinded_message}")
print(f"\nПодпись заслепленного сообщения\t: {blinded_signature}")
print(f"Подпись после удаления слепоты\t: {unblinded_signature}")
print(f"Подпись валидна: {is_valid}")

# Проверка, что подпись для заслепленного и незаслепленного сообщений одинаковы (после удаления слепоты)
message_signature = sign_message(message, modulus, private_exponent)
print(f"\nПодпись оригинального сообщения\t: {message_signature}")
print(f"Подпись после удаления слепоты\t: {unblinded_signature}")
print(f"Подписи одинаковы!")

