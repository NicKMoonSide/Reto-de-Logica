# Código Morse
"""
/*
 * Crea un programa que sea capaz de transformar texto natural a código
 * morse y viceversa.
 * - Debe detectar automáticamente de qué tipo se trata y realizar
 *   la conversión.
 * - En morse se soporta raya "—", punto ".", un espacio " " entre letras
 *   o símbolos y dos espacios entre palabras "  ".
 * - El alfabeto morse soportado será el mostrado en
 *   https://es.wikipedia.org/wiki/Código_morse.
 */
"""

# Herramiestas auxiliares
morse = {
    # letras minúsculas
    "a": ".-",
    "b": "-...",
    "c": "-.-.",
    "d": "-..",
    "e": ".",
    "f": "..-.",
    "g": "--.",
    "h": "....",
    "i": "..",
    "j": ".---",
    "k": "-.-",
    "l": ".-..",
    "m": "--",
    "n": "-.",
    "o": "---",
    "p": ".--.",
    "q": "--.-",
    "r": ".-.",
    "s": "...",
    "t": "-",
    "u": "..-",
    "v": "...-",
    "w": ".--",
    "x": "-..-",
    "y": "-.--",
    "z": "--..",
    # dígitos
    "0": "-----",
    "1": ".----",
    "2": "..---",
    "3": "...--",
    "4": "....-",
    "5": ".....",
    "6": "-....",
    "7": "--...",
    "8": "---..",
    "9": "----.",
    # letras con tildes / caracteres especiales
    "á": ".--.-",
    "é": "..-..",
    "í": "..--.",
    "ó": "---.",
    "ú": "..--",
    "ñ": "--.--",
    "ü": "..--",
    "ä": ".-.-",
    "å": ".--.-",
    " ": "",
}


def clave_por_valor(diccionario, valor):
    for clave, morse_val in diccionario.items():
        if morse_val == valor:
            return clave
    return None


# Funciones del programa
def transforma_morse_normal(texto):
    texto_normal = ""
    texto_l = texto.lower().replace("  ", " ").split(" ")
    print(texto_l)
    for i in texto_l:
        char_morse = clave_por_valor(morse, i)
        # Se controla que si el caracter no esta en el diccionario arroje "?" (fallo controlado)
        if char_morse is not None:
            texto_normal += char_morse
        else:
            texto_normal += "?"
    return texto_normal


def transforma_normal_morse(texto):
    texto_morse = ""
    texto_l = texto.lower()
    for char in texto_l:
        if char in morse:
            texto_morse += morse[char] + " "
        else:
            texto_morse += "?" + " "
    return texto_morse


desicion = input(
    "Ingrese M si quiere transformar morse a normal O N si quiere trnasformar normal a morse M/N: "
)
texto = input("Ingrese el texto a transformar: ")
if desicion.upper() == "M":
    print(transforma_morse_normal(texto))
elif desicion.upper() == "N":
    print(transforma_normal_morse(texto))
else:
    print("Opción no válida. Por favor, ingrese 'M' o 'N'.")
