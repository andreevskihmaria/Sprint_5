import random


def generate_name():
    return 'Мария'


def generate_email():
    return f'andreevskih44{random.randint(100, 999)}@yandex.ru'


def valid_password():
    return f'{random.randint(100000, 999999999)}'


def invalid_password():
    return f'{random.randint(1000, 99999)}'
