from fastapi import FastAPI

# Crear una instancia de FastAPI para manejar la API
app = FastAPI()

# Función para convertir una patente a un ID numérico único
def patente_a_id(patente: str) -> int:
    """
    Convierte una patente en su ID correspondiente.
    - La patente tiene el formato LLLLNNN (4 letras seguidas de 3 números).
    - Cada letra se convierte en un número basado en su posición en el abecedario.
    - Luego, se combina con los números de la patente para calcular un ID único.
    """
    # Separar las letras y los números de la patente
    letras = patente[:4]  # Extraemos las primeras 4 letras
    numeros = int(patente[4:])  # Convertimos los últimos 3 caracteres en número entero
    
    # Convertimos las letras en un número único utilizando base 26
    letras_num = 0
    for letra in letras:
        posicion = ord(letra) - ord('A')  # Calculamos la posición de la letra en el abecedario
        letras_num = letras_num * 26 + posicion  # Construimos el número a partir de las letras
    
    # Calculamos el ID final
    id_ = letras_num * 1000 + numeros + 1
    return id_


# Función para convertir un ID en su patente original

def id_a_patente(id_: int) -> str:
    """
    Convierte un ID en su patente correspondiente.
    - Extrae el valor de las letras y los números a partir del ID.
    """
    
    # Paso 1: Extraer la parte de las letras y la parte numérica del ID
    id_base = (id_ - 1) // 1000  # Se obtiene la parte correspondiente a las letras
    numeros = (id_ - 1) % 1000  # Se obtiene la parte numérica de la patente
    
    # Paso 2: Convertir la parte numérica en un string de 3 dígitos
    if numeros < 10:
        numeros_str = "00" + str(numeros)  # Si es menor a 10, agregamos dos ceros
    elif numeros < 100:
        numeros_str = "0" + str(numeros)  # Si es menor a 100, agregamos un cero
    else:
        numeros_str = str(numeros)  # Si es mayor o igual a 100, lo dejamos tal cual
    
    # Paso 3: Convertir la parte de las letras
    letras = ""  # Inicializamos la cadena vacía para las letras
    
    # Convertimos el número base en letras
    for _ in range(4):  # Hacemos esto 4 veces porque las patentes tienen 4 letras
        residuo = id_base % 26  # Sacamos el residuo para obtener la letra
        letra = chr(residuo + ord('A'))  # Convertimos el residuo en una letra
        letras = letra + letras  # Agregamos la letra al inicio para mantener el orden
        id_base = id_base // 26  # Dividimos id_base entre 26 para pasar a la siguiente letra
    
    # Paso 4: Retornar la patente final
    patente_final = letras + numeros_str  # Unimos las letras con los números
    return patente_final

@app.get("/patente/{id_}")
def obtener_patente(id_: int):
    """
    Retorna la patente correspondiente a un ID dado.
    - El usuario proporciona un número ID.
    - Se convierte a su equivalente en patente.
    - Se devuelve el resultado en formato JSON.
    """
    patente = id_a_patente(id_)
    return {"id": id_, "patente": patente}

@app.get("/id/{patente}")
def obtener_id(patente: str):
    """
    Retorna el ID correspondiente a una patente dada.
    - El usuario proporciona una patente en formato LLLLNNN.
    - Se convierte a su equivalente en ID.
    - Se devuelve el resultado en formato JSON.
    """
    id_ = patente_a_id(patente)
    return {"patente": patente, "id": id_}


