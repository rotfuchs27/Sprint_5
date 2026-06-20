import random
import string

# Генерация случайного email для каждого теста
def generate_random_email():
    random_str = ''.join(random.choices(string.ascii_lowercase + string.digits, k=7))
    return f"{random_str}@random.com"