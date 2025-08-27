import random, string

def generate_random_str(length, include_uppercase=True):
    charset = string.ascii_lowercase + string.digits

    if include_uppercase:
        charset += string.ascii_uppercase

    return ''.join(random.choices(charset, k=length))
