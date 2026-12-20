def tootsoh(a_text, b_text):
    try:
        a = int(a_text)
        b = int(b_text)
        hariu = a / b
    except ValueError:
        print(f"'{a_text}', '{b_text}': тоо биш утга байна")
    except ZeroDivisionError:
        print(f"{a_text} / {b_text}: 0-д хуваах боломжгүй")
    else:
        print(f"{a_text} / {b_text} = {hariu}")
    finally:
        print("Тооцоо дууслаа")


tootsoh("10", "4")
tootsoh("10", "0")
tootsoh("abc", "2")
