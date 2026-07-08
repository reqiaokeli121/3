import math
import os

history_file = "history.txt"


def add(a, b):
    return a + b


def sub(a, b):
    return a - b


def mul(a, b):
    return a * b


def div(a, b):
    if b == 0:
        raise ValueError("除数不能为0")
    return a / b


def pow_func(a, b):
    return a ** b


def sqrt_func(a):
    if a < 0:
        raise ValueError("不能对负数开方")
    return math.sqrt(a)


def save_history(exp, result):
    with open(history_file, 'a', encoding='utf-8') as f:
        f.write(f"{exp} = {result}\n")


def show_history():
    if os.path.exists(history_file):
        with open(history_file, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            print("\n历史记录：")
            for line in lines[-5:]:
                print(line.strip())


while True:
    print("\n=== 计算器 ===")
    print("1. 加法 2. 减法 3. 乘法 4. 除法")
    print("5. 幂运算 6. 开平方 7. 查看历史 8. 退出")

    choice = input("请选择：")

    if choice == '8':
        break

    elif choice == '7':
        show_history()
        continue

    try:
        if choice == '6':
            num = float(input("请输入数字："))
            result = sqrt_func(num)
            exp = f"√{num}"
            print(f"{exp} = {result}")
            save_history(exp, result)
        elif choice in ['1', '2', '3', '4', '5']:
            a = float(input("第一个数："))
            b = float(input("第二个数："))

            if choice == '1':
                result = add(a, b)
                exp = f"{a}+{b}"
            elif choice == '2':
                result = sub(a, b)
                exp = f"{a}-{b}"
            elif choice == '3':
                result = mul(a, b)
                exp = f"{a}*{b}"
            elif choice == '4':
                result = div(a, b)
                exp = f"{a}/{b}"
            else:
                result = pow_func(a, b)
                exp = f"{a}^{b}"

            print(f"{exp} = {result}")
            save_history(exp, result)
        else:
            print("无效选择")

    except ValueError as e:
        print(f"错误：{e}")
    except:
        print("发生错误")