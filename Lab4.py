import re

# Leer el archivo
with open('Text1_ALL_Processed.txt', 'r') as file:
    lineas = file.readlines()

palabras = set()

for linea in lineas:
    partes = linea.split('|', 2)  # Dividir en partes usando el '|' como separador
    if len(partes) > 2:
        textoAll = partes[2]
        palabras.update(re.findall(r'\b\w+\b', textoAll))  # Extraer palabras

# Ordenar las palabras 
palabras_ordenadas = sorted(palabras)

#Eliminar palabras de poca longitud
nuevo_vocabulario = [word for word in palabras_ordenadas if len(word) >= 3]

print("La longitud del vocabulario original es de:")
print(len(palabras_ordenadas))

print("La nueva longitud del vocabulario es de:")
print(len(nuevo_vocabulario))

# Guardar las palabras ordenadas en un archivo
with open('vocabulario.txt', 'w') as output_file:
    for palabra in palabras_ordenadas:
        output_file.write(palabra + '\n')

with open('vocabularioReducido.txt', 'w') as output_file:
    for palabra in nuevo_vocabulario:
        output_file.write(palabra + '\n')


# Procesar la consulta
with open('Texto_Query_Processed.txt', 'r') as file:
    text = file.read()

# Eliminar números y '|' con una expresión regular
textoQuery = re.sub(r'\d+\s*\|\s*', '', text)

# Dividir en palabras, eliminar duplicados usando un conjunto (set)
palabras_query = set(re.findall(r'\b\w+\b', textoQuery))

# Ordenar las palabras alfabéticamente
palabras_ordenadas_query = sorted(palabras_query)

# Guardar las palabras ordenadas en un archivo
with open('Query_Tokenizado.txt', 'w') as output_file:
    for palabra in palabras_ordenadas_query:
        output_file.write(palabra + '\n')
