class Calculadora:
    def sumar(self, a, b):
        return a + b
    def restar(self, a, b):
        return a - b
    def multiplicar(self, a, b):
        return a * b
    def dividir(self, a, b):
        if b !=0:
           return a/b
        else:
            return "error: no se puede dividir entre cero"

#programa principal

num1= float(input("ingresar el primer numero: "))
num2=float(input("ingresar el el segundo numerо: "))
calc= Calculadora()
print(f"Suma: {calc.sumar(num1, num2)}")
print(f"Resta: {calc.restar(num1, num2)}")
print(f"Multiplicación: {calc.multiplicar(num1, num2)}")
print(f"División: {calc.dividir(num1, num2)}")