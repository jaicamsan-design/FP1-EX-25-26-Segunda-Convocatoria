def codifica_rle(texto: str) -> str:
    """
    Codifica una cadena usando RLE simple.

    Cada bloque se representa como caracter seguido de cantidad,
    incluyendo los casos en los que la cantidad es 1.

    Parametros:
    texto (str): Cadena de entrada.

    Devuelve:
    str: Cadena codificada en formato RLE.
    """
    if len(texto) == 0:
        return ""

    resultado = ""
    contador = 0
    letra_anterior = None

    for i in texto:
        while letra_anterior == None or i == letra_anterior:
            letra_anterior = i
            contador += 1

                resultado += i
                resultado += contador                
    return resultado
