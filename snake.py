#IMPORTACIÓN DE LIBRERIAS
import tkinter as tk
from tkinter import messagebox

import random as r

#VARIABLES GLOBALES
tablero=[
    [0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,1,0,0,0],
    [0,0,0,0,0,0,0,0,0,0],
    [0,0,0,0,0,0,0,0,0,0]
]

vivo = True
movimiento = 4

snake = [
    [2,6],
    [2,5],
    [2,4],
]

#FUNCIONES PRINCIPALES

def detectar_tecla(event):

    global movimiento

    teclas = {
        "Up": 1,
        "Down": 2,
        "Left": 3,
        "Right": 4
    }

    # Direcciones contrarias
    contrarias = {
        1: 2,  # Arriba -> Abajo
        2: 1,  # Abajo -> Arriba
        3: 4,  # Izquierda -> Derecha
        4: 3   # Derecha -> Izquierda
    }

    if event.keysym in teclas:

        nueva_direccion = teclas[event.keysym]

        # Comprobar que no sea la dirección contraria
        if nueva_direccion != contrarias[movimiento]:
            movimiento = nueva_direccion

def mover_serpiente():
    global vivo

    if not vivo:
        return

    nueva_cabeza = snake[0].copy()

    match movimiento:
        case 1:
            nueva_cabeza[0] -= 1
        case 2:
            
            nueva_cabeza[0] += 1
        case 3:
            nueva_cabeza[1] -= 1
        case 4:
            nueva_cabeza[1] += 1

    # Comprobar límites
    if (nueva_cabeza[0] < 0 or nueva_cabeza[0] >= 5 or
        nueva_cabeza[1] < 0 or nueva_cabeza[1] >= 10):

        vivo = False
        messagebox.showerror("", "GAME OVER")
        return

    # Comprobar si comió
    comio = nueva_cabeza == [manzana["x"], manzana["y"]]

    # Comprobar colisión con el cuerpo
    cuerpo = snake if comio else snake[:-1]

    if nueva_cabeza in cuerpo:
        vivo = False
        messagebox.showerror("", "GAME OVER")
        return

    # Agregar nueva cabeza
    snake.insert(0, nueva_cabeza)

    # Si no comió, eliminar la cola
    if not comio:
        snake.pop()
    else:
        generar_manzana()

    dibujar_tablero()

    ventana.after(200, mover_serpiente)

def generar_manzana():

    while True:
        m_x = r.randint(0, 4)
        m_y = r.randint(0, 9)

        if [m_x, m_y] not in snake:
            break

    global manzana

    manzana = {
        "x": m_x,
        "y": m_y
    }

def reiniciar_todo():
    global vivo, snake, movimiento

    snake = [[2, 5]]
    movimiento = 4
    vivo = True

    generar_manzana()
    dibujar_tablero()

    mover_serpiente()

#FUNCIONES AUXILIARES
def cambiar_mov(mov):
    global movimiento
    movimiento = mov

def cambiar_tablero(x,y,valor):
    tablero[x][y] = valor

def dibujar_tablero():

    canva.delete("all")

    # Dibujar cuadrícula
    for fila in range(5):
        for columna in range(10):

            canva.create_rectangle(
                (columna * 75) + 2,
                (fila * 75) + 2,
                (columna * 75) + 77,
                (fila * 75) + 77,
                outline="#000000"
            )

    # Dibujar manzana
    canva.create_oval(
        (manzana["y"] * 75) + 15,
        (manzana["x"] * 75) + 15,
        (manzana["y"] * 75) + 61,
        (manzana["x"] * 75) + 61,
        fill="#FF0000"
    )

    # Dibujar serpiente
    for segmento in snake:

        fila = segmento[0]
        columna = segmento[1]

        canva.create_oval(
            (columna * 75) + 7,
            (fila * 75) + 7,
            (columna * 75) + 72,
            (fila * 75) + 72,
            fill="#00FF00"
        )

#MAIN
def main():
    global ventana
    ventana = tk.Tk()
    ventana.geometry("1000x600")
    ventana.title("Snake")
    ventana.resizable(False,False)

    global canva
    canva = tk.Canvas(
        ventana,
        width=800,
        height=400,
        bg= "#FFFFFF"
    )
    canva.pack()

    generar_manzana()
    dibujar_tablero()

    reiniciar = tk.Button(
        ventana,
        text="Reiniciar",
        command= lambda: reiniciar_todo()
    )
    reiniciar.pack()
    
    mover_serpiente()

    ventana.bind("<KeyPress>", detectar_tecla)
    ventana.bind("<r>", lambda event: reiniciar_todo())
    ventana.focus_set()
    ventana.mainloop()

main()

