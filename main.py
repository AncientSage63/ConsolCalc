from operations import *
import argparse

parser = argparse.ArgumentParser(description="Консольный калькулятор")

parser.add_argument("expression", nargs="?", help="Выражение для вычисления, например '2+2'")

args = parser.parse_args()

if args.expression:
    print(search_skob(args.expression))

else:
    os.system("clear || cls")
    print("Для выхода используйте команду exit (также можно .exit /exit)\n")
    print("Для просмотра всей истории используйте команду history (также можно .history или /history)\n")
    if len(history) > 0:
        print("=======================История=======================\n")

        i = 0
        list_history = list()
        for dd in reversed(history):
            if i < 5:
                list_history.append(dd)
            else:
                break
            i += 1
        
        for d in reversed(list_history):
            print(f"● [{d[3]} - {d[2]}]: {d[0]} = {d[1]}\n")
        print("=====================================================\n\n")

    while True:
        try:
            input_user = input("Введите пример >>> ")
            if input_user == "exit" or input_user == ".exit" or input_user == "/exit":
                break
            elif input_user == "history" or input_user == ".history" or input_user == "/history":
                print_history()
                continue
            print(f"\nВывод >>> {search_skob(input_user)}\n")
        except Exception as e:
            print(f"[FATAL ERROR]: {e}")
