import math


def giai_pt_bac_2(a: float, b: float, c: float) -> str:
    if a == 0:
        if b == 0:
            return "Phuong trinh vo nghiem." if c != 0 else "Phuong trinh vo so nghiem."
        x = -c / b
        return f"Phuong trinh bac nhat co nghiem x = {x:g}"

    delta = b**2 - 4 * a * c
    if delta < 0:
        return "Phuong trinh vo nghiem thuc."
    if delta == 0:
        x = -b / (2 * a)
        return f"Phuong trinh co nghiem kep x1 = x2 = {x:g}"

    sqrt_delta = math.sqrt(delta)
    x1 = (-b - sqrt_delta) / (2 * a)
    x2 = (-b + sqrt_delta) / (2 * a)
    return f"Phuong trinh co 2 nghiem phan biet: x1 = {x1:g}, x2 = {x2:g}"


def main() -> None:
    try:
        a = float(input("Nhap a: "))
        b = float(input("Nhap b: "))
        c = float(input("Nhap c: "))
    except ValueError:
        print("Vui long nhap dung dinh dang so (vi du: 1, -5, 2.5).")
        return

    print(giai_pt_bac_2(a, b, c))


if __name__ == "__main__":
    main()
