history = []
result = None

print("=" * 40)
print("  КАЛЬКУЛЯТОР С ПАМЯТЬЮ")
print("=" * 40)
print("Вводи: число оператор число")
print("Или: оператор число (использует прошлый результат)")
print("Или: история / выход")
print("-" * 40)

while True:
    if result is not None:
        print(f"[{result}]")

    user_input = input("> ").strip()

    if not user_input:
        continue

    if user_input.lower() in ("выход", "exit", "quit"):
        print("GoodBye")
        break

    parts = user_input.split()

    if len(parts) == 2 and result is not None:
        op, b_str = parts
        a = result

    elif len(parts) == 3:
        a_str, op, b_str = parts
    else:
        print("Формат: число оператор число (например: 5 + 3)")
        continue

    try:
        if len(parts) == 3:
            a = float(a_str)
        b = float(b_str)
    except ValueError:
        print("Это не число")
        continue    


    if op == "+":
        result = a + b
    elif op == "-":
        result = a - b
    elif op == "*":
        result = a * b
    elif op == "/":
        if b == 0:
            print("На ноль делить нельзя!")
            continue
        result = a / b
    elif op == "**" or op == "^":
        result = a ** b
    else:
        print(f"Неизвестный оператор: {op}")
        continue
    
    # Сохраняем в историю и показываем
    if len(parts) == 3:
        entry = f"{a} {op} {b} = {result}"
    else:
        entry = f"{a} {op} {b} = {result}"
    
    history.append(entry)
    print(f"= {result}")   