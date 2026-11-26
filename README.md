# Motor de Validación Lógica: El Consultor de Despliegue en la Nube

Proyecto correspondiente al curso **Matemática Discreta 1 (FUN-03)**, sección **FCV1**, periodo **C3-2026**, en **Universidad CENFOTEC** (Grupo 5 — Ana Valeria Barquero Sancho).

## Descripción del proyecto
Sistema experto basado en lógica proposicional diseñado para evaluar si una configuración de infraestructura cloud es lógicamente consistente con las reglas del dominio de **El Consultor de Despliegue en la Nube**, identificando qué regla se incumple cuando existe incompatibilidad.

### Elementos del inventario (E1–E8)
- **E1:** IaaS
- **E2:** PaaS
- **E3:** SaaS
- **E4:** FaaS / Serverless
- **E5:** Contenedores
- **E6:** Edge Computing
- **E7:** Nube Privada
- **E8:** Nube Híbrida

### Proposiciones atómicas (p–w)
- **p:** El proveedor administra el sistema operativo principal del entorno evaluado.
- **q:** El cliente administra el sistema operativo principal del entorno evaluado.
- **r:** El servicio ofrece al usuario una aplicación completa y lista para utilizar.
- **s:** Las aplicaciones o cargas de trabajo se ejecutan en unidades aisladas y portables (contenedores).
- **t:** Los recursos de infraestructura están dedicados exclusivamente a una organización.
- **u:** Parte del procesamiento se realiza cerca del lugar donde se generan los datos.
- **v:** La solución integra dos o más entornos de infraestructura diferentes.
- **w:** Las funciones o cargas de trabajo se ejecutan bajo demanda o en respuesta a eventos.

### Restricción principal corregida
- **R1 — ¬(p ∧ q):** El proveedor y el cliente no pueden administrar simultáneamente el mismo sistema operativo principal del entorno evaluado.

## Modalidades del sistema
1. **Modo Verificación:** Recibe una asignación completa de valores de verdad para las proposiciones atómicas, evalúa restricciones globales y reglas de los modelos, y reporta si la configuración es **VÁLIDA** o **INVÁLIDA** junto con las reglas incumplidas.
2. **Modo Interactivo:** Formula preguntas binarias (`s`/`n`) de forma progresiva y aplica **poda lógica** temprana al detectar contradicciones antes de completar todas las preguntas.

## Requisitos y ejecución
- **Python 3.9 o superior** (no requiere librerías externas).


```bash
python motor_validacion.py
python test_motor.py
