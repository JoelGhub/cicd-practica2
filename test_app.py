# Tests para la aplicación
# Estos tests verifican que las funciones funcionan correctamente

from app import saludar, sumar

def test_saludar():
    """Test para la función saludar"""
    resultado = saludar("Ana")
    assert resultado == "¡Hola, Ana!"
    print("✓ Test saludar: PASADO")

def test_sumar():
    """Test para la función sumar"""
    resultado = sumar(5, 3)
    assert resultado == 8
    print("✓ Test sumar: PASADO")

def test_sumar_negativos():
    """Test para sumar números negativos"""
    resultado = sumar(-5, 3)
    assert resultado == -2
    print("✓ Test sumar negativos: PASADO")

if __name__ == "__main__":
    print("=== Ejecutando Tests ===")
    test_saludar()
    test_sumar()
    test_sumar_negativos()
    print("✓ Todos los tests pasaron")
