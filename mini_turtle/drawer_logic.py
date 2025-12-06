# mini_turtle/drawer_logic.py

# ----- 1. Estado global -----
posicion_x = 0   # Aquí guardamos la posición actual

# ----- 2. Función adelante -----
def adelante(pasos):
    """
    Avanza hacia la derecha aumentando la posición.
    """
    global posicion_x
    posicion_x += pasos
    print(f"[adelante] Nueva posicion_x = {posicion_x}")

# ----- 3. Función abajo -----
def abajo(pasos):
    """
    Simula moverse hacia abajo.
    No cambia la posición horizontal.
    """
    print(f"[abajo] Bajando {pasos} pasos desde columna {posicion_x}")

# ----- 4. Función reiniciar -----
def reiniciar():
    """
    Reinicia la posición_x a 0.
    """
    global posicion_x
    posicion_x = 0
    print("[reiniciar] La posición se ha reiniciado a 0.")
