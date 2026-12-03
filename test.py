try:
    a = float(input("被除数: "))
    b = float(input("除数: "))
    result = a / b
    print(f"{a} ÷ {b} = {result:.2f}")
except ValueError:
    print("请输入有效数字")
except ZeroDivisionError:
    print("除数不能为零")