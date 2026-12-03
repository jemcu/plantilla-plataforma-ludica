"""Utilidades de seguridad para almacenar y verificar contraseñas con PBKDF2-SHA256."""

import hashlib
import hmac
import secrets

ALGORITMO = "pbkdf2_sha256"
ITERACIONES = 600_000
BYTES_SAL = 16


def generar_hash(contrasena: str) -> str:
    """Genera un hash PBKDF2-SHA256 con sal aleatoria de 16 bytes."""
    sal = secrets.token_bytes(BYTES_SAL)
    derivado = hashlib.pbkdf2_hmac("sha256", contrasena.encode("utf-8"), sal, ITERACIONES)
    return f"{ALGORITMO}${ITERACIONES}${sal.hex()}${derivado.hex()}"


def verificar_contrasena(contrasena: str, hash_guardado: str) -> bool:
    """Verifica una contraseña contra un hash almacenado usando comparación en tiempo constante."""
    partes = hash_guardado.split("$")
    if len(partes) != 4:
        return False
    algoritmo, iteraciones_txt, sal_hex, hash_esperado_hex = partes
    if algoritmo != ALGORITMO:
        return False
    try:
        iteraciones = int(iteraciones_txt)
        sal = bytes.fromhex(sal_hex)
    except ValueError:
        return False
    derivado = hashlib.pbkdf2_hmac("sha256", contrasena.encode("utf-8"), sal, iteraciones)
    return hmac.compare_digest(derivado.hex(), hash_esperado_hex)
