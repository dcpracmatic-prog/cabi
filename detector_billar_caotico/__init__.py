"""Detector de caos y mezcla para el billar de Sinaí.

Clasifica una trayectoria como regular, caótica o caótica y mezclada a
partir de dos cantidades medidas (F y R), por conteo de choques, sin
integrar la trayectoria.

Referencia: Balderas Hernández, A. S. (2026). arXiv preprint.
"""
from .sinai import paso, correr
from .superposicion import correr_superposicion, correr_nulo
from .nicomaco import (pesos_nicomaco, z_nic, s_nic_sigma, s_sigma,
                       correr_nicomaco, correr_nicomaco_colisiones,
                       control_fases)
from .espiral import correr_espiral, correr_nulo_sesgado, veredicto_espiral
from .gue import (ANGULOS, p_gue, p_goe, p_poisson, espacios_normalizados,
                  F_gue, F_poisson, ks_espaciamientos, ceros_desde_z,
                  ensamble_z, espaciamientos_desde_zs,
                  espaciamientos_crudos_desde_zs, tasa_teorica_iid,
                  ic_tasa, ic_media_espaciado, bootstrap_bloques,
                  calibracion_poisson, sensibilidad_umbral)
from .detector import veredicto

__version__ = "0.1.0"

__all__ = [
    "paso", "correr",
    "correr_superposicion", "correr_nulo",
    "pesos_nicomaco", "z_nic", "s_nic_sigma", "s_sigma",
    "correr_nicomaco", "correr_nicomaco_colisiones", "control_fases",
    "correr_espiral", "correr_nulo_sesgado", "veredicto_espiral",
    "ANGULOS", "p_gue", "p_goe", "p_poisson", "espacios_normalizados",
    "F_gue", "F_poisson", "ks_espaciamientos", "ceros_desde_z",
    "ensamble_z", "espaciamientos_desde_zs", "espaciamientos_crudos_desde_zs",
    "tasa_teorica_iid", "ic_tasa", "ic_media_espaciado", "bootstrap_bloques",
    "calibracion_poisson", "sensibilidad_umbral",
    "veredicto",
    "__version__",
]
