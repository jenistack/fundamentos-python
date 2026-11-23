import random
import string

def generar_contrasena(longitud,incluir_mayuscula=True, incluir_minuscula=True,incluir_numeros=True,incluir_caracteres=True):
    caracteres=''
    if incluir_mayuscula:
        caracteres += string.ascii_uppercase
    if incluir_minuscula:
        caracteres += string.ascii_lowercase
    if incluir_numeros:
        caracteres += string.digits
    if incluir_caracteres:
        caracteres += string.punctuation

    contrasena = ''.join(random.choice(caracteres) for i in range(longitud))
    return contrasena