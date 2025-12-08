
def suma(a: float, b: float) -> float:
    if not isinstance(a, float):
        print("Error en el parámetro 'a'")
    if not isinstance(b, float):
        print("Error en el parámetro 'b'")
    return a + b

def resta(a: float, b: float) -> float:
    return a - b

def multiplicar(a: float, b: float) -> float:
    return a * b

def dividir(a: float, b: float) -> float:
    return a / b
