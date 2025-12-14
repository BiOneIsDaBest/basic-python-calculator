num1 = int(input("Frist Number: "))
num2 = int(input("Second Number: "))
num3 = 0

def multiply():
    return num1 * num2
    

def devide():
    return num1 / num2
    
def total():
    return num1 + num2

def minues():
    return num1 - num2

switcher = {
    1: total,
    2: minues,
    3: multiply,
    3: devide

}

print("\n---\n") #\n = newline character
print(f"Your num is: (1) {num1} (2) {num2}")
print("\n---\n") #\n = newline character

print("Press 1: to caculate total (+)")
print("Press 2: to caculate minues (-)")
print("Press 3: to caculate mutiply (*)")
print("Press 4: to caculate devide (/)")

# Lấy lựa chọn của người dùng
choice = int(input("Chọn phép toán: "))

if choice in switcher:
    result = switcher[choice]()  # Gọi hàm tương ứng với lựa chọn
    print(f"Kết quả của:{num1} và {num2} : {result}")
else:
    print("Lựa chọn không hợp lệ!")