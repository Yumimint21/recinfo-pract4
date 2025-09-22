import string as st
import re as r
import nltk
from nltk.stem import PorterStemmer


# Función para procesar el contenido
def procesar_contenido(texto):
    # Reemplazar '-' y '_' por espacios usando expresiones regulares
    texto = r.sub(r'[-_/]', ' ', texto)
    
    # Convertir a minúsculas
    texto = texto.lower()
    
    # Eliminar signos de puntuación
    texto = texto.translate(str.maketrans('', '', st.punctuation))
    
    # Eliminar números
    texto = r.sub(r'\d+', '', texto)
    
    # Tokenizar el texto
    palabras = texto.split()
    
    # Eliminar palabras vacías
    filename = 'common_words'
    with open(filename, 'r', encoding='utf-8') as archivo:
        lines = archivo.read()
    vacias = lines.split()
    palabras = [word for word in palabras if word not in vacias]
    
    # Truncar palabras usando Porter Stemming
    stemmer = PorterStemmer()
    palabras_procesadas = [stemmer.stem(word) for word in palabras]
    
    # Unir las palabras procesadas en una cadena de texto
    return ' '.join(palabras_procesadas)

filename = 'cacm.all'

# Abrir el archivo
with open(filename, 'r', encoding='utf-8') as archivo:
    lines = archivo.readlines()

# Variables para guardar los datos 
lista_procesada = []
lista_procesada_filtrada = []
actual_id = ""
titulo_actual = ""
cuerpo_actual = ""

# Convertir la lista lines en una lista iterable
lines_iter = iter(lines)

# Recorrer la lista línea por línea
for line in lines_iter:
    if line.startswith(".I"):  # Cuando encuentra un .I guarda el ID
        if actual_id or titulo_actual or cuerpo_actual:  # Si hay valores ya almacenados, se guardan
            lista_procesada.append(f"{actual_id} | {titulo_actual} | {cuerpo_actual.strip()}")
            contenido_procesado = procesar_contenido(cuerpo_actual.strip())
            lista_procesada_filtrada.append(f"{actual_id} | {titulo_actual} | {contenido_procesado}")
        actual_id = line.split()[1]
        titulo_actual = ""
        cuerpo_actual = ""
    elif line.startswith(".T"):  # Cuando encuentra un .T guarda el título
        titulo_actual = next(lines_iter).strip()
    elif line.startswith(".W"):  # Cuando encuentra un .W guarda el cuerpo
        cuerpo_actual = ""
        for cuerpo in lines_iter:
            if cuerpo.startswith("."):
                break
            cuerpo_actual += cuerpo.strip() + " "

# Guardar la última entrada
if actual_id or titulo_actual or cuerpo_actual:
    lista_procesada.append(f"{actual_id} | {titulo_actual} | {cuerpo_actual.strip()}")
    contenido_procesado = procesar_contenido(cuerpo_actual.strip())
    lista_procesada_filtrada.append(f"{actual_id} | {titulo_actual} | {contenido_procesado}")

# Guardar en archivos los datos procesados
with open('Text1_ALL.txt', 'w') as archivo_salida:
    for line in lista_procesada:
        archivo_salida.write(line + "\n")

with open('Text1_ALL_Processed.txt', 'w') as archivo_salida:
    for line in lista_procesada_filtrada:
        archivo_salida.write(line + "\n")

#------ Procesar el segundo archivo ------#

filename = 'query.text'

with open(filename, 'r', encoding='utf-8') as archivo:
    lines = archivo.readlines()

lista_procesada = []
lista_procesada_filtrada = []
actual_id = ""
cuerpo_actual = ""

lines_iter = iter(lines)

for line in lines_iter:
    if line.startswith(".I"):
        if actual_id or cuerpo_actual:
            lista_procesada.append(f"{actual_id} | {cuerpo_actual.strip()}")
            contenido_procesado = procesar_contenido(cuerpo_actual.strip())
            lista_procesada_filtrada.append(f"{actual_id} | {contenido_procesado}")
        actual_id = line.split()[1]
        cuerpo_actual = ""
    elif line.startswith(".W"):
        cuerpo_actual = ""
        for cuerpo in lines_iter:
            if cuerpo.startswith("."):
                break
            cuerpo_actual += cuerpo.strip() + " "

if actual_id or cuerpo_actual:
    lista_procesada.append(f"{actual_id} | {cuerpo_actual.strip()}")
    contenido_procesado = procesar_contenido(cuerpo_actual.strip())
    lista_procesada_filtrada.append(f"{actual_id} | {contenido_procesado}")

# Guardar en archivos los datos procesados
with open('Texto_Query.txt', 'w') as archivo_salida:
    for line in lista_procesada:
        archivo_salida.write(line + "\n")

with open('Texto_Query_Processed.txt', 'w') as archivo_salida:
    for line in lista_procesada_filtrada:
        archivo_salida.write(line + "\n")

