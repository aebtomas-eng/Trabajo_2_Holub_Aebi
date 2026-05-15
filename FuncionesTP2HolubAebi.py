from PIL import Image 
import matplotlib.pyplot as plt
import numpy as np
def calcular_paleta(Nivel:int)->list:
    """
    Esta función usa el nivel de color ingresado por el usuario para retornar la paleta de posibles valores
    """
    posibles_valores=[0]
    for j in range(1,Nivel):
        posibilidad=255*(j+1)/Nivel
        posibles_valores+=[posibilidad]
    return(posibles_valores)
def comparar_valor(valor:int,niveles:list)-> int: 
    """
    Esta función revisa los promedios de los valores y compara para ver a que color de la paleta se parece más, devolviendo ese color
    """
    for n in range(0,len(niveles)):
        if niveles[n]<=valor<=niveles[n+1]:
            distancia1=abs(niveles[n]-valor)
            distancia2=abs(niveles[n+1]-valor)
            
            if distancia1>distancia2:
                return(niveles[n+1])
            else:
                return(niveles[n])
            
def reshape_canales_gris(canal:list,bloques_h:int,bloques_v:int,tamaño:int)->list:
    """
    Esta función agrupa los niveles de color por su luminicidad usando su ecuación y el ratio
    """
    for i in range(0,bloques_h):
        for j in range(0,bloques_v):
            r=rojo[i*tamaño:i*tamaño+tamaño, j*tamaño:j*tamaño+tamaño]
            a=azul[i*tamaño:i*tamaño+tamaño, j*tamaño:j*tamaño+tamaño]
            v=verde[i*tamaño:i*tamaño+tamaño, j*tamaño:j*tamaño+tamaño]
            lumonocidad=((a*0.11)+(v*0.58)+(r*0.29))
            ratio=np.sum(lumonocidad)/tamaño**2
            if ratio>=128:
                valor=255
            else:
                valor=0
            canal[i*tamaño:i*tamaño+tamaño, j*tamaño:j*tamaño+tamaño]=valor
    return(canal)
def reshape_canales(canal:list,bloques_h:int,bloques_v:int,tamaño:int,paleta:list)->list:
    """
    Esta función agrupa los niveles de color y les asigna el más cercano a la paleta
    """
    for i in range(0,bloques_h):
        for j in range(0,bloques_v):
            mini_matriz=canal[i*tamaño:i*tamaño+tamaño, j*tamaño:j*tamaño+tamaño]
            suma=np.sum(mini_matriz)
            promedio=suma/tamaño**2
            valor=comparar_valor(promedio,paleta)
            canal[i*tamaño:i*tamaño+tamaño, j*tamaño:j*tamaño+tamaño]=valor
    return(canal)
no_condicion=True
while no_condicion:
    ruta=input("Ingrese la ruta de la imagen: ")
    try:
        open(ruta)
        no_condicion=False
    except FileNotFoundError:
        print('No se encontro el archivo, vuelva a intentar')
no_condicion=True
while no_condicion:
    estilo=input("Seleccione el método (pixel/ascii): ").lower()
    if estilo=="pixel" or estilo=="ascii":
        no_condicion=False
    else:
        print("Escriba explicitamente 'pixel' o 'ascii'")
def guardar_ascii_art(ascii_art: str, ruta_salida: str):
    with open(ruta_salida, 'w') as f:
        f.write(ascii_art)