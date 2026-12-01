# ============================================================================
# PROYECTO COLABORATIVO - LENGUAJES INTERPRETATIVOS (GRUPO 202037696_75)
# Estudiante: Jorge Andrés Aldana Holguín (GitHub: Jaaldanaho1)
# Rol: Redactor Técnico
# ============================================================================


# ############################################################################
# PARTE 1: TAREA 2 - ESCENARIO 5
# GESTIÓN DE VOLTAJE EN BANCO DE BATERÍAS DE NODO UNAD (SENSOR INA219)
# ############################################################################

VOLTAJE_MINIMO_FLOTACION: float = 21.0
VOLTAJE_MAXIMO_FLOTACION: float = 27.5
VOLTAJE_CRITICO_SOBRETENSION: float = 30.0
MAX_CICLOS_SIMULACION: int = 15


def evaluar_estado_bateria(v_actual: float) -> tuple[str, float, bool]:
    """Evaluar las restricciones físicas del banco de baterías (INA219).

    Parámetros:
        v_actual (float): Lectura de voltaje actual en voltios.

    Retorna:
        tuple[str, float, bool]: Mensaje de estado, nuevo voltaje y bandera.
    """
    if v_actual > VOLTAJE_CRITICO_SOBRETENSION:
        msg = "PELIGRO: Sobretensión extrema (>30V). Fusible abierto."
        return msg, v_actual, False

    if v_actual < VOLTAJE_MINIMO_FLOTACION:
        msg = "Protección: Desconexión de carga por descarga baja (<21V)."
        return msg, v_actual + 1.0, True

    if VOLTAJE_MINIMO_FLOTACION <= v_actual <= VOLTAJE_MAXIMO_FLOTACION:
        msg = "Protección: Sistema operativo en flotación segura (21V-27.5V)."
        return msg, v_actual + 0.2, True

    msg = "Protección: Disipador térmico activado (>27.5V)."
    return msg, v_actual - 1.5, True


def ejecutar_tarea_2() -> None:
    """Ejecutar el lazo de control del banco de baterías (Tarea 2)."""
    chequeo_baterias: bool = True
    voltios: float = 20.0
    ciclo: int = 1

    print("=" * 72)
    print("TAREA 2: GESTIÓN DE BANCO DE BATERÍAS - NODO UNAD (SENSOR INA219)")
    print("=" * 72)

    while chequeo_baterias and ciclo <= MAX_CICLOS_SIMULACION:
        mensaje, voltios, chequeo_baterias = evaluar_estado_bateria(voltios)
        print(
            f"Ciclo {ciclo:02d} | Voltaje: {voltios:5.2f} V | "
            f"Estado: {mensaje}"
        )
        ciclo += 1

    print("=" * 72)
    print("Fin de la ejecución de la Tarea 2.\n")


# ############################################################################
# PARTE 2: TAREA 3 - ESCENARIO 2
# MAPEO DE DATASHEET Y CONSULTA SEGURA DE MEMORIA (SENSOR MPU6050)
# ############################################################################

REGISTRO_MPU6050: dict[str, dict[str, str | int]] = {
    "0x3B": {
        "register_name": "ACCEL_XOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000,
    },
    "0x3D": {
        "register_name": "ACCEL_YOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000,
    },
    "0x6B": {
        "register_name": "PWR_MGMT_1",
        "bit_mask": 0x40,
        "sampling_rate": 100,
    },
}


def consultar_registro_mpu(direccion: str) -> bool:
    """Consultar de forma segura una dirección en el mapa del MPU6050.

    Parámetros:
        direccion (str): Dirección hexadecimal del registro (ej. '0x3B').

    Retorna:
        bool: True si el registro existe, False en caso contrario.
    """
    datos = REGISTRO_MPU6050.get(direccion)

    if datos is None:
        print(
            f"\n[ERROR] La dirección '{direccion}' NO existe en el mapa "
            "de memoria del MPU6050."
        )
        print(
            f" -> Direcciones válidas disponibles: "
            f"{list(REGISTRO_MPU6050.keys())}"
        )
        return False

    mascara = int(datos["bit_mask"])
    print(f"\n[REGISTRO ENCONTRADO] Dirección: {direccion}")
    print(f"  * Nombre del Registro : {datos.get('register_name')}")
    print(f"  * Máscara de Bits     : {hex(mascara)} ({mascara})")
    print(f"  * Frecuencia Muestreo : {datos.get('sampling_rate')} Hz")
    return True


def ejecutar_tarea_3() -> None:
    """Ejecutar el sistema interactivo de consulta de registros (Tarea 3)."""
    max_consultas: int = 3
    contador: int = 0

    print("\n" + "=" * 72)
    print("TAREA 3: SISTEMA DE CONSULTA DE MEMORIA - SENSOR MPU6050")
    print("=" * 72)
    print(f"Nota: Tiene un límite de {max_consultas} consultas permitidas.")
    print("Escriba 'SALIR' en cualquier momento para finalizar.\n")

    while contador < max_consultas:
        prompt = (
            f"Consulta [{contador + 1}/{max_consultas}] - "
            "Ingrese dirección Hexadecimal (ej. 0x3B): "
        )
        entrada = input(prompt).strip()

        if entrada.upper() == "SALIR":
            print("\n[INFO] Salida voluntaria solicitada por el usuario.")
            break

        if not entrada:
            print(
                "[ADVERTENCIA] Debe ingresar una dirección válida. "
                "Intente de nuevo.\n"
            )
            continue

        consultar_registro_mpu(entrada)
        contador += 1
        print("-" * 72)

    print("\n[SISTEMA FINALIZADO] Fin de la ejecución de la Tarea 3.")


# ############################################################################
# PUNTO DE ENTRADA PRINCIPAL
# ############################################################################

def main() -> None:
    """Ejecutar secuencialmente la Tarea 2 y la Tarea 3."""
    ejecutar_tarea_2()
    input("Presione ENTER para continuar con la Tarea 3...")
    ejecutar_tarea_3()


if __name__ == "__main__":
    main()