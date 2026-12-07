def area(width, height):
    return width * height

def perimeter(width, height):
    return 2 * (width + height)

if __name__ == "__main__":
    width = float(input("Ширина: "))
    height = float(input("Высота: "))

    print("Площадь:", area(width, height))
    print("Периметр:", perimeter(width, height))