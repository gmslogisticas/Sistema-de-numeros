def par_impar(numero):
    if numero % 2 == 0:
        return "par"
    else:
        return "impar"

def tipo_numero(numero):
    if numero > 0:
        return ("positivo")
    elif numero < 0:
        return ("negativo")
    else:
        return ("Zero")