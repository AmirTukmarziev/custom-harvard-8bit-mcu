#assembler ver 0.2

dictionary = {
    # Регистры
    "A1": "00",
    "A2": "01",
    "A3": "10",
    "A4": "11",

    # Системные / пустые операции
    "WAIT": "0000",      # 0000 - Ничего

    # Работа с памятью и данными
    "LOAD": "0001",      # Ax + 0001 ++ Num - Загрузка числа из РОМ в регистр
    "MOVE": "0010",      # Ax + 0010 ++ Ay - Копирование числа из одного регистра в другой
    "STORERAM": "0011",  # Ax + 0011 ++ AdrRAM - Загрузка числа из регистра в РАМ
    "LOADRAM": "0100",   # Ax + 0100 ++ AdrRAM - Загрузка числа из РАМ в регистр

    # Арифметика (АЛУ)
    "ADD": "0101",       # Ax + 0101 ++ Ay - Сложение двух регистров
    "SUB": "0110",       # Ax + 0110 ++ Ay - Разность двух регистров
    "INC": "0111",       # Ax + 0111 - Прибавление единицы к числу в регистре
    "DEC": "1000",       # Ax + 1000 - Вычитание единицы от числа в регистре

    # Ветвление и сравнение
    "JUMP": "1001",      # 1001 ++ AdrROM - Безусловный прыжок на строку кода
    "COMPARE": "1010",   # Ax + 1010 ++ Ay - Вывод для сравнения (через Ax - Ay) двух значений на регистрах
    "JUMPZ": "1011",     # 1011 ++ AdrROM - Условный (Если A0 у АЛУ == 0) прыжок на строку кода
    "JUMPC": "1100",     # 1100 ++ AdrROM - Условный (Если Ax < Ay) прыжок на строку кода

    # Ввод / вывод и управление
    "PRINT": "1101",     # Ax + 1101 - Вывод значения с регистра на внешний выход микроконтроллера
    "INPUT": "1110",     # Ax + 1110 - Ввод внешнего входа микроконтроллера на регистр
    "STOP": "1111"       # 1111 - Остановка счетчика состояний
}


def translate():
    input_path = r"C:\Users\Amirio\Desktop\Схематика\Дигитал\MK\assembler\program.txt"
    output_path = r"C:\Users\Amirio\Desktop\Схематика\Дигитал\MK\assembler\program.bin"

    with open(input_path, encoding="utf-8") as file:
        lines = file.readlines()

    line_to_addr = {}
    current_addr = 0

    for line_num, line in enumerate(lines, start=1):
        line_to_addr[line_num] = current_addr
        parts = line.replace(",", " ").split()
        if not parts:
            continue

        cmd = parts[0]
        if cmd in {"MOVE", "ADD", "SUB", "COMPARE", "LOAD", "STORERAM", "LOADRAM", "JUMP", "JUMPZ", "JUMPC"}:
            current_addr += 2
        else:
            current_addr += 1

    newString = []

    for line_num, line in enumerate(lines, start=1):
        parts = line.replace(",", " ").split()
        if not parts:
            continue

        cmd = parts[0]

        if cmd in {"MOVE", "ADD", "SUB", "COMPARE"}:
            op = dictionary[cmd]
            reg1 = dictionary[parts[1]]
            reg2 = dictionary[parts[2]]

            newString.append(reg1 + op + "00")
            newString.append(reg2 + "000000")

        elif cmd in {"LOAD", "STORERAM", "LOADRAM"}:
            op = dictionary[cmd]
            reg1 = dictionary[parts[1]]
            num = format(int(parts[2]), "08b")

            newString.append(reg1 + op + "00")
            newString.append(num)

        elif cmd in {"JUMP", "JUMPZ", "JUMPC"}:
            if len(parts) < 2:
                print(f"Ошибка в строке {line_num}: у команды {cmd} не указан номер строки для перехода!")
                return

            op = dictionary[cmd]
            target_line = int(parts[1])
            target_addr = line_to_addr[target_line]

            newString.append("00" + op + "00")
            newString.append(format(target_addr, "08b"))

        elif cmd in {"INC", "DEC", "INPUT", "PRINT"}:
            op = dictionary[cmd]
            reg1 = dictionary[parts[1]]

            newString.append(reg1 + op + "00")

        elif cmd in {"WAIT", "STOP"}:
            op = dictionary[cmd]
            newString.append("00" + op + "00")

        else:
            print(f"Ошибка в строке {line_num}: неизвестная команда '{cmd}'")
            return

    with open(output_path, "wb") as out_file:
        byte_data = bytes([int(b, 2) for b in newString])
        out_file.write(byte_data)

translate()
