# Gato y Raton (MiniMax)

## Como ejecutar

```bash
python minimax_lab.py
```

## Reglas de esta version del juego

- Tablero fijo de `5x5`.
- Maximo de `10` turnos del raton.
- Si el gato alcanza al raton, gana el gato.
- Si el raton sobrevive 10 turnos, gana el raton.

## Como se juega

1. Al iniciar, eliges rol: `raton` o `gato`.
2. En tu turno te mueves con `W/A/S/D`.
3. El personaje controlado por la computadora decide con MiniMax.
4. Puedes salir escribiendo `salir`.

## Conceptos aplicados

- Tablero como matriz bidimensional.
- Distancia Manhattan para evaluar estados.
- MiniMax recursivo para elegir movimientos.
- Heuristica de maximizacion (raton) y minimizacion (gato).

## Simbolos del tablero

- `R`: raton
- `G`: gato
- `.`: casilla vacia

## Resumen del proceso

- Que cree: un juego de gato y raton en consola con MiniMax, tablero fijo 5x5 y eleccion de rol.
- Que funciono: la toma de decisiones de la IA con MiniMax y el flujo de turnos humano/IA.
- Que fue un desastre: al principio lo simplifique demasiado y habia quedado sin MiniMax real.
- Mi mejor "aja": al separar estado terminal, evaluacion y minimax, el codigo quedo mas corto y cumplio con el challenge sin errores.
