from typing import Dict, List, Tuple


PREDICADOS_DESCRIPCION: Dict[str, str] = {
    "p": "El proveedor administra el sistema operativo principal del entorno evaluado.",
    "q": "El cliente administra el sistema operativo principal del entorno evaluado.",
    "r": "El servicio ofrece al usuario una aplicación completa y lista para utilizar.",
    "s": "Las aplicaciones o cargas de trabajo se ejecutan en unidades aisladas y portables (contenedores).",
    "t": "Los recursos de infraestructura están dedicados exclusivamente a una organización.",
    "u": "Parte del procesamiento se realiza cerca del lugar donde se generan los datos (Edge).",
    "v": "La solución integra dos o más entornos de infraestructura diferentes (Híbrida).",
    "w": "Las funciones o cargas de trabajo se ejecutan bajo demanda o en respuesta a eventos (Serverless).",
}


def evaluar_restricciones_globales(hechos: Dict[str, bool]) -> List[str]:
    """Evalúa restricciones globales sobre los hechos conocidos (parciales o completos)."""
    violaciones: List[str] = []
    p = hechos.get("p")
    q = hechos.get("q")
    r = hechos.get("r")
    w = hechos.get("w")

    # Restricción corregida: proveedor y cliente no administran simultáneamente el mismo SO principal
    if p is True and q is True:
        violaciones.append(
            "R1 ¬(p ∧ q) violada: el proveedor y el cliente no pueden administrar "
            "simultáneamente el mismo sistema operativo principal."
        )

    # Restricción complementaria del modelo simplificado
    if r is True and w is True:
        violaciones.append(
            "R2 ¬(r ∧ w) violada: una aplicación empaquetada lista para usuario final (r) "
            "no se modela simultáneamente como función disparada por evento (w)."
        )

    return violaciones


def evaluar_modelos(hechos: Dict[str, bool]) -> Dict[str, bool]:
    """Evalúa la fórmula bicondicional simplificada de cada elemento E1..E8."""
    p = hechos["p"]
    q = hechos["q"]
    r = hechos["r"]
    s = hechos["s"]
    t = hechos["t"]
    u = hechos["u"]
    v = hechos["v"]
    w = hechos["w"]

    return {
        "E1 (IaaS)": q and (not p),
        "E2 (PaaS)": p and (not q) and (not r) and (not w),
        "E3 (SaaS)": p and r and (not q),
        "E4 (FaaS / Serverless)": p and w and (not q),
        "E5 (Contenedores)": s and (p or q),
        "E6 (Edge Computing)": u and (p or q),
        "E7 (Nube Privada)": t and (p or q),
        "E8 (Nube Híbrida)": v and (p or q),
    }


def modo_verificacion(configuracion: Dict[str, bool]) -> Tuple[bool, List[str], List[str]]:
    """Evalúa una configuración completa y retorna (es_valida, modelos_compatibles, incumplimientos)."""
    incumplimientos = evaluar_restricciones_globales(configuracion)
    resultados_modelos = evaluar_modelos(configuracion)
    compatibles = [modelo for modelo, cumple in resultados_modelos.items() if cumple]

    if not compatibles:
        incumplimientos.append(
            "Ningún modelo E1..E8 satisface exactamente la combinación ingresada en el modelo simplificado."
        )

    es_valida = len(incumplimientos) == 0
    return es_valida, compatibles, incumplimientos


def modo_interactivo() -> None:
    """Ejecuta entrevistas binarias (Sí/No) con poda lógica temprana."""
    print("\n--- MODO INTERACTIVO (PODA LÓGICA) ---")
    orden_preguntas = ["p", "q", "r", "w", "s", "t", "u", "v"]
    hechos: Dict[str, bool] = {}

    for pred in orden_preguntas:
        while True:
            resp = input(f"¿{pred}: {PREDICADOS_DESCRIPCION[pred]} (s/n): ").strip().lower()
            if resp in ("s", "si", "sí", "n", "no"):
                hechos[pred] = resp.startswith("s")
                break
            print("Entrada inválida. Responda 's' o 'n'.")

        violaciones = evaluar_restricciones_globales(hechos)
        if violaciones:
            print("\n[PODA LÓGICA ACTIVADA] El caso en construcción ya es INVÁLIDO:")
            for v_msg in violaciones:
                print(f"  - {v_msg}")
            print("Se descarta la rama restante por contradicción lógica.\n")
            return

    valida, compatibles, incumplimientos = modo_verificacion(hechos)
    print("\n--- RESULTADO DEL MODO INTERACTIVO ---")
    print("Estado final:", "VÁLIDA" if valida else "INVÁLIDA")
    if compatibles:
        print("Modelos compatibles:", ", ".join(compatibles))
    for inc in incumplimientos:
        print("Detalle:", inc)


def ejecutar_pruebas_base() -> None:
    """Ejecuta casos de ejemplo para validar configuración válida e inválida."""
    caso_valido = {
        "p": True, "q": False, "r": True, "s": False,
        "t": False, "u": False, "v": False, "w": False,
    }
    valida_1, comp_1, inc_1 = modo_verificacion(caso_valido)
    print("Caso 1 (Esperado VÁLIDO - SaaS):", valida_1, comp_1, inc_1)

    caso_invalido = {
        "p": True, "q": True, "r": False, "s": False,
        "t": False, "u": False, "v": False, "w": False,
    }
    valida_2, comp_2, inc_2 = modo_verificacion(caso_invalido)
    print("Caso 2 (Esperado INVÁLIDO - R1 ¬(p ∧ q)):", valida_2, comp_2, inc_2)


if __name__ == "__main__":
    print("=== MOTOR DE VALIDACIÓN LÓGICA: EL CONSULTOR DE DESPLIEGUE EN LA NUBE ===")
    print("1. Ejecutar pruebas automáticas de Modo Verificación")
    print("2. Iniciar Modo Interactivo (poda lógica)")
    opcion = input("Seleccione una opción (1 o 2): ").strip()
    if opcion == "2":
        modo_interactivo()
    else:
        ejecutar_pruebas_base()