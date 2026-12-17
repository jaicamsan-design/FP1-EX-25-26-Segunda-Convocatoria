def suma_factoriales_hasta(n: int) -> int | None:
    """
    Calcula la suma de factoriales desde 0 hasta n.

    Si n es negativo, devuelve None.

    Parametros:
    n (int): Limite superior de la suma.

    Devuelve:
    int | None: Suma 0! + 1! + ... + n!, o None si n < 0.
    """
    if n < 0:
        return None

    resultado = 1
    factorial = 1
    for i in range(1, n+1):
        factorial = factorial * i
        resultado += factorial

    return resultado