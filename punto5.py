# Función para encontrar la palabra más larga en una frase
def palabra_mas_larga(frase):

  palabras = frase.split()
  palabra_larga = ""
  longitud_maxima = 0

  for palabra in palabras:
    longitud = len(palabra)
    if longitud > longitud_maxima:
      longitud_maxima = longitud
      palabra_larga = palabra

  return palabra_larga, longitud_maxima

# Solicitar al usuario que ingrese una frase
frase_usuario = input("Escribe una frase: ")
# Llamar a la función y mostrar el resultado
palabra, longitud = palabra_mas_larga(frase_usuario)

print("La palabra más larga es ",palabra," con una longitud de ",longitud,".")
# kenner pacheco polo , Danyerson velasquez pacheco