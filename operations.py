import json, os, datetime
path_to_history = os.path.join(os.path.dirname(__file__), "history.json")

all_operations = ["+", "-", "*", "/", "//", "**"]

relevance_operations = ["*", "/", "//", "**"]


def split_numbers(string: str):
    l = list()
    last_index = 0

    dop_index = 0
    for index in range(len(string)):
        index += 1 + dop_index

        if string[index - 1 : index + 1] in all_operations:
            if index == 1:
                l.append(None)
                last_index = index + 1
                continue
            if string[last_index : index - 1] in all_operations:
                l.append(None)
                last_index = index
                continue
            if string[last_index : index - 1] == "":
                l.append(None)
                last_index = index
                continue
            l.append(string[last_index : index - 1])
            last_index = index + 1
            dop_index += 1

        elif string[index - 1 : index] in all_operations:
            if index == 1:
                l.append(None)
                last_index = index
                continue
            if string[last_index : index - 1] in all_operations:
                l.append(None)
                last_index = index
                continue
            if string[last_index : index - 1] == "":
                l.append(None)
                last_index = index
                continue
            l.append(string[last_index : index - 1])
            last_index = index

    if string[-1] not in all_operations:
        l.append(string[last_index:-1] + string[-1])
    else:
        l.append(None)
    return l


def split_operations(string: str):
    l = list()
    dop_i = 0
    for i in range(len(string)):
        i += dop_i
        if i < len(string):
            if string[i : i + 2] in all_operations:
                l.append(string[i : i + 2])
                dop_i += 1
            elif string[i] in all_operations:
                l.append(string[i])
        else:
            break
    return l


def clear_operations_in_string(string: str):
    output = string
    for operation in all_operations:
        if operation in output:
            output = output.replace(operation, "")
    return output


def sort_operations_by_relevance(operations: list):
    index = 0
    list_indexes = []
    for operator in operations:
        if operator in relevance_operations:
            list_indexes.append(index)
        index += 1
    return list_indexes


def counting(string: str):
    if len(string) == 0:
        raise Exception("Запрос пустой.")
    if not str(clear_operations_in_string(string)).isdigit():
        raise Exception("Запрещенно вводить буквы!")
    list_numbers = split_numbers(string)
    if None in list_numbers:
        raise Exception("Вы пропустили одно или несколько чисел.")

    list_operations = split_operations(string)

    relevance_operators = sort_operations_by_relevance(list_operations)

    if len(relevance_operators) > 0:
        for y in range(len(relevance_operators)):
            idx = relevance_operators[y]
            op = list_operations[idx]

            if op == "*":
                result = int(list_numbers[idx]) * int(list_numbers[idx + 1])
            elif op == "/":
                result = int(list_numbers[idx]) / int(list_numbers[idx + 1])
            elif op == "**":
                result = int(list_numbers[idx]) ** int(list_numbers[idx + 1])
            elif op == "//":
                result = int(list_numbers[idx]) // int(list_numbers[idx + 1])

            list_numbers[idx] = str(result)
            list_numbers.pop(idx + 1)
            list_operations.pop(idx)

            # Обновляем оставшиеся индексы, так как списки сдвинулись
            for z in range(y + 1, len(relevance_operators)):
                if relevance_operators[z] > idx:
                    relevance_operators[z] -= 1

    len_numbers = len(list_numbers)
    len_operations = len(list_operations) + 1
    if len_numbers != len_operations:
        raise Exception("Неправильное выражение")

    output = list_numbers[0]
    i = 0
    for op in range(len(list_operations)):
        if list_operations[op] == "+":
            output = int(output) + int(list_numbers[i + 1])
        elif list_operations[op] == "-":
            output = int(output) - int(list_numbers[i + 1])
        elif list_operations[op] == "*":
            output = int(output) * int(list_numbers[i + 1])
        elif list_operations[op] == "/":
            output = int(output) / int(list_numbers[i + 1])
        elif list_operations[op] == "//":
            output = int(output) // int(list_numbers[i + 1])
        elif list_operations[op] == "**":
            output = int(output) ** int(list_numbers[i + 1])
        i += 1
    return output


def search_skob(string: str):
    if "(" in string and ")" in string:
        sample = string
        while "(" in string and ")" in string:
            close = string.index(")")
            openn = string[:close].rindex("(")
            str_skob = string[openn + 1 : close]
            value = counting(str_skob)
            string = string.replace(f"({str_skob})", str(value))
        result = counting(string)
        save_in_history(sample, str(result), datetime.datetime.now().strftime("%d.%m.%Y"), datetime.datetime.now().strftime("%H:%M:%S"))
        return result

    elif ")" in string and "(" not in string or "(" in string and ")" not in string:
        raise Exception(
            "Ошибка в логике скобок, скорее всего вы пропустили закрывающую, или открывающую."
        )
    else:
        result = counting(string)
        save_in_history(string, str(result), datetime.datetime.now().strftime("%d.%m.%Y"), datetime.datetime.now().strftime("%H:%M:%S"))
        return result


def load_history():
    try:
        with open(path_to_history, 'r', encoding="utf-8") as f:
            history = json.load(f)
        return history
    except (json.JSONDecodeError, FileNotFoundError):
        return list()


def save_in_history(sample: str, result: str, date: str, time: str):
    history.append((sample, result, date, time))
    with open(path_to_history, 'w', encoding="utf-8") as f:
        json.dump(history, f, indent=4, ensure_ascii=False)


def print_history():
    os.system("cls || clear")
    if len(history) > 0:
        print("=======================История=======================\n")
        for d in history:
            print(f"● [{d[3]} - {d[2]}]: {d[0]} = {d[1]}\n")
        print("=====================================================\n\n")
    else:
        print("● История пустая\n")
    input("Нажмите Enter, чтобы закрыть историю >>> ")
    os.system("cls || clear")
    print("Для выхода используйте команду exit (также можно .exit /exit)")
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


history = load_history()
