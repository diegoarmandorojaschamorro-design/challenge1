import random

# Estructura de datos base del juego
tamaño = 5
max_turnos_raton = 10
# Profundidad maxima de busqueda para MiniMax.
profundidad_max = 3
# Lista de movimientos posibles
direcciones = [(-1, 0), (1, 0), (0, -1), (0, 1)]
# A las keys [w/s/a/d] le dan valor osea un diccionario
teclas = {'w': (-1, 0), 'a': (0, -1), 's': (1, 0), 'd': (0, 1)}


def esta_en_tablero(pos):
    return 0 <= pos[0] < tamaño and 0 <= pos[1] < tamaño
    


def movimientos_posibles(pos):
    # Expansion de estados: hijos del nodo actual en el arbol de juego.
    return [(pos[0] + dr, pos[1] + dc) for dr, dc in direcciones if esta_en_tablero((pos[0] + dr, pos[1] + dc))]


def distancia_manhattan(a, b):
    # Distancia Manhattan
    return abs(a[0] - b[0]) + abs(a[1] - b[1])
          # Distancia vertical + Distancia horizontal

def estado_terminal(raton, gato, turnos_raton):
    if raton == gato:
        return True, -100
    if turnos_raton >= max_turnos_raton:
        return True, 100
    return False, 0


def evaluar_estado(raton, gato, turnos_raton):
    termino, valor = estado_terminal(raton, gato, turnos_raton)
    if termino:
        return valor
    # Heuristica: combina distancia y turnos restantes para estimar ventaja del raton.
    return distancia_manhattan(raton, gato) * 5 + (max_turnos_raton - turnos_raton) * 2
          # la distancia entre el raton y el gato lo multiplica por * 5 osea le da un valor de peso prioritario al minimax elevado 
          # y en turnos restantes tambien le da un valor pero menor para que asi el minimax priorize en este caso la distancia que al turno restante

def minimax(raton, gato, turnos_raton, turno_raton, profundidad):
    # Funcion MiniMax recursiva (maximiza raton, minimiza gato).
    termino, valor = estado_terminal(raton, gato, turnos_raton)
    if termino:
        return valor
    # Corte por profundidad.
    if profundidad == 0:
        return evaluar_estado(raton, gato, turnos_raton)

    if turno_raton:
        mejor = -10**9
        for mov in movimientos_posibles(raton):
            val = minimax(mov, gato, turnos_raton + 1, False, profundidad - 1)
            mejor = max(mejor, val)
        return mejor

    mejor = 10**9
    for mov in movimientos_posibles(gato):
        val = minimax(raton, mov, turnos_raton, True, profundidad - 1)
        mejor = min(mejor, val)
    return mejor


def mejor_movimiento_ia(raton, gato, turnos_raton, turno_raton):
    if turno_raton:
        candidatos = movimientos_posibles(raton)
        mejor_valor = -10**9
        mejor_mov = candidatos[0]
        for mov in candidatos:
            val = minimax(mov, gato, turnos_raton + 1, False, profundidad_max - 1)
            if val > mejor_valor:
                mejor_valor = val
                mejor_mov = mov
        return mejor_mov

    candidatos = movimientos_posibles(gato)
    mejor_valor = 10**9
    mejor_mov = candidatos[0]
    for mov in candidatos:
        val = minimax(raton, mov, turnos_raton, True, profundidad_max - 1)
        if val < mejor_valor:
            mejor_valor = val
            mejor_mov = mov
    return mejor_mov


def dibujar_tablero(raton, gato):
    # Tablero como matriz bidimensional (lista de listas).
    grilla = [['.' for _ in range(tamaño)] for _ in range(tamaño)]
    grilla[raton[0]][raton[1]] = 'R'
    grilla[gato[0]][gato[1]] = 'G'
    print('\n'.join(' '.join(fila) for fila in grilla))


def pedir_rol():
    while True:
        rol = input('Elige tu rol [raton/gato]: ').strip().lower()
        if rol in ('raton', 'gato'):
            return rol
        print('Entrada invalida.')


def pedir_movimiento(pos):
    validos = set(movimientos_posibles(pos))
    while True:
        tecla = input('Movimiento [W/A/S/D] o salir: ').strip().lower()
        if tecla == ('salir'):
            return None
        if tecla in teclas:
            nueva_pos = (pos[0] + teclas[tecla][0], pos[1] + teclas[tecla][1])
            if nueva_pos in validos:
                return nueva_pos
        print('Movimiento invalido.')


def iniciar_juego():
    rol = pedir_rol()
    raton = (random.randrange(tamaño), random.randrange(tamaño))
    gato = raton
    while gato == raton:
        gato = (random.randrange(tamaño), random.randrange(tamaño))

    turno_raton = True
    turnos_raton = 0

    while True:
        print(f'\nTurno del {"raton" if turno_raton else "gato"} | Turnos raton: {turnos_raton}/{max_turnos_raton}')
        dibujar_tablero(raton, gato)

        termino, valor = estado_terminal(raton, gato, turnos_raton)
        if termino:
            print('El raton escapo.' if valor > 0 else 'El gato atrapo al raton.')
            return

        if turno_raton:
            if rol == 'raton':
                mov = pedir_movimiento(raton)
                if mov is None:
                    print('Partida finalizada por el jugador.')
                    return
                raton = mov
            else:
                raton = mejor_movimiento_ia(raton, gato, turnos_raton, True)
            turnos_raton += 1
            turno_raton = False
        else:
            if rol == 'gato':
                mov = pedir_movimiento(gato)
                if mov is None:
                    print('Partida finalizada por el jugador.')
                    return
                gato = mov
            else:
                gato = mejor_movimiento_ia(raton, gato, turnos_raton, False)
            turno_raton = True

iniciar_juego()