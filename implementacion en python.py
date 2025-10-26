#punto 13 y 12
# Clase base que representa una operación matemática
# Contiene dos números y un método genérico para calcular
class Operacion:
    def __init__(self, num1, num2):
        self.num1 = num1  # Primer número
        self.num2 = num2  # Segundo número
    
    # Método que será sobrescrito por las clases hijas
    def calcular(self):
        return 0


# Clase hija que realiza una suma
# Sobrescribe el método calcular de la clase base
class Suma(Operacion):
    def calcular(self):
        return self.num1 + self.num2


# Clase hija que realiza una resta
class Resta(Operacion):
    def calcular(self):
        return self.num1 - self.num2


# Clase hija que realiza una multiplicación
class Multiplicacion(Operacion):
    def calcular(self):
        return self.num1 * self.num2


# Clase hija que realiza una división
class Division(Operacion):
    def calcular(self):
        # Validación para evitar división por cero
        if self.num2 != 0:
            return self.num1 / self.num2
        return "Error: División por cero"

#punto 14
# Ejemplo de polimorfismo
# La misma función recorrerá diferentes tipos de operaciones heredadas
operaciones = [
    Suma(10, 5),
    Resta(10, 5),
    Multiplicacion(10, 5),
    Division(10, 5)
]

# Se ejecuta el método calcular dependiendo del tipo del objeto
for operacion in operaciones:
    print(f"{operacion.__class__.__name__} = {operacion.calcular()}")
