def validar_contrasena(cadena):
    if len(cadena)<10:
          return False
    if '@' not in cadena and '.' not in cadena:
            return False
    for numero in range(0,10):
         if str(numero) in cadena:
              True
    mayuscula=cadena.upper()
    for letra in mayuscula:
        if letra in cadena:
            minuscula=cadena.lower()
            for letra in minuscula:
                if letra in cadena:
                    True
    return True         