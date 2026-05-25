all_operations = ("+", "-", "*", "/", "//", "**")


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


def counting(string: str):
    if len(string) == 0:
        return "[Error]: Запрос пустой."
    if not str(clear_operations_in_string(string)).isdigit():
        return "[Error]: Запрещенно вводить буквы!"
    list_numbers = split_numbers(string)
    if None in list_numbers:
        return "[Error]: Вы пропустили одно или несколько чисел"
    list_operations = split_operations(string)

    len_numbers = len(list_numbers)
    len_operations = len(list_operations) + 1
    if len_numbers != len_operations:
        return "[Error]: Неправильное вражение"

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
