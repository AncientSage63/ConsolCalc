from operations import *

while True:
    try:
        input_user = input("Введите пример >>> ")
        print(f"\nВывод >>> {search_skob(input_user)}\n")
    except Exception as e:
        print(f"[FATAL ERROR]: {e}")
