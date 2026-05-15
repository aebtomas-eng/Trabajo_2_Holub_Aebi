from FuncionesTP2HolubAebi import * 
from PIL import Image 
import matplotlib.pyplot as plt
import numpy as np
imagen = Image.open(ruta)
array_imagen = np.array(imagen)
dim = array_imagen.shape
if estilo=='pixel':
    no_condicion=True
    while no_condicion:
        tamaño=(input("Ingrese tamaño de bloques: "))
        if tamaño.isdecimal():
            if int(tamaño)>=1:
                tamaño=int(tamaño)
                no_condicion=False
            else:
                print('ingrese un valor >=1')
        else:
            print('ingrese un valor entero')
    no_condicion=True    
    while no_condicion:
        nivel=(input("Ingrese nivel de color: "))
        if nivel.isdecimal():
            if int(nivel)>=1:
                nivel=int(nivel)
                no_condicion=False
            else:
                print('ingrese un valor >=1')
        else:
            print('ingrese un valor entero')
    nombre_archivo=input('Ingrese el nombre del archivo a guardar: ')
    bloques_Horizontales=dim[0]//tamaño
    bloques_Verticales=dim[1]//tamaño
    new_size=(bloques_Verticales*tamaño,bloques_Horizontales*tamaño)
    imagen_redimensionada = imagen.resize(new_size)
    array_imagen = np.array(imagen_redimensionada)
    rojo = array_imagen[:, :, 0]
    verde = array_imagen[:, :, 1]
    azul = array_imagen[:, :, 2]
    
    if nivel==1:
        rojo_unificado=reshape_canales_gris(rojo,bloques_Horizontales,bloques_Verticales,tamaño)
        verde_unificado=reshape_canales_gris(verde,bloques_Horizontales,bloques_Verticales,tamaño)
        azul_unificado=reshape_canales_gris(azul,bloques_Horizontales,bloques_Verticales,tamaño)
        array_suma=[rojo_unificado]+[verde_unificado]+[azul_unificado]
        array_suma=np.stack([rojo_unificado, verde_unificado,azul_unificado], axis=2)
        plt.imshow(array_suma)
        plt.axis('off')
        plt.savefig(nombre_archivo)
    else:
        paleta=calcular_paleta(nivel)
        rojo_unificado=reshape_canales(rojo,bloques_Horizontales,bloques_Verticales,tamaño,paleta)
        verde_unificado=reshape_canales(verde,bloques_Horizontales,bloques_Verticales,tamaño,paleta)
        azul_unificado=reshape_canales(azul,bloques_Horizontales,bloques_Verticales,tamaño,paleta)
        array_suma=[rojo_unificado]+[verde_unificado]+[azul_unificado]
        array_suma=np.stack([rojo_unificado, verde_unificado,azul_unificado], axis=2)
        plt.imshow(array_suma)
        plt.axis('off')
        plt.savefig(nombre_archivo)
elif estilo=="ascii":
    no_condicion=True
    while no_condicion:
        tamaño=(input("Ingrese ancho: "))
        if tamaño.isdecimal():
            if int(tamaño)>=3:
                tamaño=int(tamaño)
                no_condicion=False
            else:
                print('ingrese un valor >=3')
        else:
            print('ingrese un valor entero')
    nombre_archivo=input("Ingrese nombre del archivo a guardar: ")
    ratio= dim[0]/dim[1]
    alt_nuevo= ratio*tamaño
    new_size = (int(tamaño),int((alt_nuevo)*0.45))
    imagen_redimensionada = imagen.resize(new_size)
    array_redimensionada = np.array(imagen_redimensionada)
    rojo = array_redimensionada[:, :, 0]
    verde = array_redimensionada[:, :, 1]
    azul = array_redimensionada[:, :, 2]
    lumonocidad=((azul*0.11)+(verde*0.58)+(rojo*0.29))
    PALETA = r"$@B%8&WM#*oahkbdpqwmZO0QLCJUYXzcvunxrjft/\|()1{}[]?-_+~<>i!lI;:,\"^`'. "
    max = np.max(lumonocidad)
    min = np.min(lumonocidad)
    lumonocidad_normalizada = (lumonocidad-min)/(max-min)
    cadena=""
    for i in lumonocidad_normalizada:
        cadena+="\n"
        for j in i:
            w=round((1 - j)*(69))
            cadena+=PALETA[w]
    guardar_ascii_art(cadena,nombre_archivo)