import os
import platform
import socket
import sys
from datetime import datetime


def fibonacci(n):
    """Первые n чисел Фибоначчи."""
    numbers = [0, 1]
    while len(numbers) < n:
        numbers.append(numbers[-1] + numbers[-2])
    return numbers[:n]


def main():
    print(f"Привет! Это мой первый Docker-образ.")
    print()
    print("=== Где выполняется код ===")
    print(f"ID контейнера: {socket.gethostname()}")
    print(f"Версия Python: {sys.version.split()[0]}")
    print(f"Система: {platform.system()} {platform.machine()}")
    print(f"Время запуска: {datetime.now():%Y-%m-%d %H:%M:%S}")
    print()
    print("=== Числа Фибоначчи ===")
    print(fibonacci(15))


if __name__ == "__main__":
    main()