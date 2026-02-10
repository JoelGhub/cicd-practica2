# Aplicación Simple de Ejemplo
# Esta es una aplicación básica para demostrar el pipeline CI/CD

def saludar(nombre):
    """Función que devuelve un saludo personalizado"""
    return f"¡Hola, {nombre}!"

def sumar(a, b):
    """Función que suma dos números"""
    return a + b

def main():
    """Función principal de la aplicación"""
    print("=== Aplicación de Práctica CI/CD ===")
    print(saludar("Estudiante"))
    print(f"Ejemplo de suma: 5 + 3 = {sumar(5, 3)}")
    print("✓ Aplicación ejecutada correctamente")

if __name__ == "__main__":
    main()
