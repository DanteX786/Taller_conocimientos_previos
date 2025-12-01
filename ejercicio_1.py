def suma_num(num1,num2,num3):
    return num1+num2+num3
print(suma_num(float(input("Ingrese su primer numero: ")),   
float(input("Ingrese su segundo numero: ")),
float(input("Ingrese su tercer numero: "))))

def suma_num(num1, num2, num3):
    return num1 + num2 + num3

while True:
    try:
        num1 = float(input("Ingrese su primer número: "))
        num2 = float(input("Ingrese su segundo número: "))
        num3 = float(input("Ingrese su tercer número: "))
        resultado = suma_num(num1, num2, num3)
        print(f"La suma de los tres números es: {resultado}")
        break
    except ValueError:
        print("❌ Error: Debe ingresar solo números. Inténtelo nuevamente.\n")


