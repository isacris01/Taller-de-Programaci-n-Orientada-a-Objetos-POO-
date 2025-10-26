// Clase base
class Operacion {
    public double num1;
    public double num2;

    public Operacion(double num1, double num2) {
        this.num1 = num1;
        this.num2 = num2;
    }

    // Método para sobrescribir
    public double calcular() {
        return 0;
    }
}

// Clase hija 1: Suma
class Suma extends Operacion {
    public Suma(double num1, double num2) {
        super(num1, num2);
    }

    @Override
    public double calcular() {
        return num1 + num2;
    }
}

// Clase hija 2: Resta
class Resta extends Operacion {
    public Resta(double num1, double num2) {
        super(num1, num2);
    }

    @Override
    public double calcular() {
        return num1 - num2;
    }
}

// Clase principal para ejecutar el programa
public class Main {

    // Metodo que demuestra polimorfismo
    public static void hacerCalcular(Operacion op) {
        System.out.println(op.calcular());
    }

    public static void main(String[] args) {
        
        // Crear objetos de las clases hijas
        Suma suma = new Suma(10, 5);
        Resta resta = new Resta(10, 5);

        // Usar la misma función con diferentes objetos
        hacerCalcular(suma);  // 15
        hacerCalcular(resta); // 5
    }
}
