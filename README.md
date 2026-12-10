# detector-billar-caotico

Detector de caos y mezcla para el billar de Sinaí. Clasifica una trayectoria
como **regular**, **caótica** o **caótica y mezclada** a partir de dos
cantidades medidas (F y R), por conteo de choques, sin integrar la trayectoria.

## Instalación

```bash
pip install detector-billar-caotico
```

Requiere Python 3.10–3.12 y NumPy < 2. NumPy 2.x cambia los conteos enteros
(por ejemplo, 1,389 vectores emitidos en vez de 1,404), así que la dependencia
está fijada para reproducir los resultados.

## Uso desde Python

```python
from detector_billar_caotico import correr_superposicion, veredicto

r = correr_superposicion(n=20000, base=0.4321, m=8, delta=1e-8, r_disp=0.35)
print(r["R"], r["F_media"])
print(veredicto(r))
```

## Uso desde la terminal

```bash
detector-billar-caotico --angulo 0.4321 --n 20000
detector-billar-caotico --angulo 1.1234 --n 20000 --r 0.35
detector-billar-caotico --m 1          # una sola trayectoria
```

## API pública

- `correr`, `paso`: núcleo del billar de Sinaí.
- `correr_superposicion`, `correr_nulo`: ensamble de trayectorias correlacionadas
  y modelo nulo.
- `z_nic`, `correr_nicomaco`, `correr_nicomaco_colisiones`, `control_fases`,
  y funciones relacionadas: suma de fases de Nicómaco.
- `correr_espiral`, `correr_nulo_sesgado`, `veredicto_espiral`: espiral de zeta.
- Pruebas GUE: `ks_espaciamientos`, `bootstrap_bloques`, `calibracion_poisson`,
  `sensibilidad_umbral`, `ceros_desde_z`, `ensamble_z`, y otras.
- `veredicto`: clasificación del resultado de `correr_superposicion`.

## Veredicto

- **REGULAR**: la trayectoria nunca toca el dispersor. No hay canal, R = 0.
- **CAÓTICO Y MEZCLADO**: hay choques con el dispersor, |R − 0.5| ≤ 0.02 y
  |F − 0.5| ≤ 0.02.
- **CAÓTICO, SIN MEZCLAR TODAVÍA**: hay choques, pero F o R siguen lejos de 0.5.
  Hace falta más n, porque el error cae como 1/√n.

## Parámetros por defecto

| Parámetro | Valor |
|-----------|-------|
| M (trayectorias) | 8 |
| δ (escala de Lyapunov) | 10⁻⁸ |
| σ (peso de la espiral) | 0.5 |
| r (radio del dispersor) | 0.35 |
| Ángulo base | 0.4321 rad |
| n (choques) | 20 000 |

## Desarrollo

```bash
git clone https://github.com/dcpracmatic-prog/cabi.git
cd cabi
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[test]"
python -m pytest tests/ -q
```

## Cita

```bibtex
@misc{balderas2026chaos,
  author = {Balderas Hern\'{a}ndez, Arturo Salvador},
  title  = {A chaos and mixing detector in the Sina\'{\i} billiard:
             correlated trajectory ensemble, zeta spiral,
             and the Poisson confirmation},
  year   = {2026},
  note   = {arXiv preprint}
}
```

## Licencia

MIT. Ver `LICENSE`.
