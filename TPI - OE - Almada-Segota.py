import csv
from datetime import datetime

# --- FUNCIONES DE PERSISTENCIA DE DATOS (CSV) ---
def cargar_empleados(archivo="empleados.csv"):
    """Carga los empleados desde el archivo CSV a un diccionario en memoria."""
    empleados = {}
    try:
        with open(archivo, mode='r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                # Guardamos por legajo (string) para evitar conflictos de conversión inicial
                empleados[row['legajo']] = {
                    'nombre': row['nombre'],
                    'dias_disponibles': int(row['dias_disponibles'])
                }
    except FileNotFoundError:
        print(f"Error: No se encontró el archivo '{archivo}'.")
    return empleados

def guardar_empleados(empleados, archivo="empleados.csv"):
    """Sincroniza los cambios de saldo de vuelta al archivo CSV."""
    with open(archivo, mode='w', encoding='utf-8', newline='') as f:
        fieldnames = ['legajo', 'nombre', 'dias_disponibles']
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for legajo, datos in empleados.items():
            writer.writerow({
                'legajo': legajo,
                'nombre': datos['nombre'],
                'dias_disponibles': datos['dias_disponibles']
            })

def registrar_solicitud(legajo, inicio, fin, dias, estado, archivo="solicitudes.csv"):
    """Registra el historial de la solicitud en un archivo CSV independiente."""
    existe_archivo = True
    try:
        with open(archivo, mode='r') as f: pass
    except FileNotFoundError:
        existe_archivo = False

    with open(archivo, mode='a', encoding='utf-8', newline='') as f:
        fieldnames = ['legajo', 'fecha_inicio', 'fecha_fin', 'dias', 'estado']
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        if not existe_archivo:
            writer.writeheader()
        writer.writerow({
            'legajo': legajo,
            'fecha_inicio': inicio.strftime('%Y-%m-%d'),
            'fecha_fin': fin.strftime('%Y-%m-%d'),
            'dias': dias,
            'estado': estado
        })

# --- FUNCIONES DE VALIDACIÓN DE ENTRADAS ---

def solicitar_legajo(empleados):
    """Solicita el legajo y valida que exista en la base de datos."""
    while True:
        legajo = input("\nHola. Soy el asistente virtual de vacaciones de NovaTech | Ingresá tu número de legajo. (o 'salir'): ").strip()
        if legajo.lower() == 'salir':
            return None
        if legajo in empleados:
            return legajo
        print("Error: El legajo no existe en el sistema. Intente nuevamente.")

def solicitar_fecha(mensaje):
    """Solicita una fecha y asegura que cumpla con el formato requerido."""
    while True:
        entrada = input(mensaje).strip()
        try:
            fecha = datetime.strptime(entrada, "%Y-%m-%d")
            return fecha
        except ValueError:
            print("Error: Formato inválido. Utilice el formato AAAA-MM-DD (Ej: 2026-07-15).")

def solicitar_decision_supervisor():
    """Asegura que el supervisor responda estrictamente A o R."""
    while True:
        decision = input("¿El Supervisor aprueba o rechaza la solicitud? (A/R): ").strip().upper()
        if decision in ['A', 'R']:
            return decision
        print("Error: Opción no válida. Ingrese 'A' para aprobar o 'R' para rechazar.")

# --- FLUJO PRINCIPAL DEL CHATBOT ---

def main():
    print("=== BIENVENIDO AL BOT DE VACACIONES NOVATECH ===")
    
    # 1. Cargar datos iniciales
    empleados = cargar_empleados()
    if not empleados:
        print("No se pudo iniciar el bot debido a la falta de datos de empleados.")
        return

    continuar = True
    while continuar:
        # 2. Identificación del empleado
        legajo = solicitar_legajo(empleados)
        if legajo is None:
            break
        
        empleado = empleados[legajo]
        saldo_actual = empleado['dias_disponibles']
        print(f"\nEmpleado: {empleado['nombre']} | Saldo disponible: {saldo_actual} días")

        if saldo_actual <= 0:
            print("El empleado no cuenta con días disponibles para solicitar.")
            continue

        # 3. Solicitud de Fechas y Cálculo de días
        while True:
            fecha_inicio = solicitar_fecha("Ingrese la Fecha de Inicio (AAAA-MM-DD): ")
            fecha_fin = solicitar_fecha("Ingrese la Fecha de Fin (AAAA-MM-DD): ")
            
            if fecha_fin < fecha_inicio:
                print("Error: La fecha de fin no puede ser anterior a la fecha de inicio. Reintente.")
                continue
            
            # Sumamos 1 para incluir el día de inicio en el conteo total de vacaciones
            dias_solicitados = (fecha_fin - fecha_inicio).days + 1
            break

        print(f"Días solicitados totales: {dias_solicitados}"\
            "\nTu solicitud fue registrada como Pendiente.")

        # 4. Validación de Reglas de Negocio (Saldo disponible)
        if dias_solicitados > saldo_actual:
            print(f"Saldo insuficiente (Solicitó {dias_solicitados} pero posee {saldo_actual}). Rechazado automáticamente.")
            registrar_solicitud(legajo, fecha_inicio, fecha_fin, dias_solicitados, "Rechazado (Saldo Insuficiente)")
            continue

        # 5. Decisión del Supervisor
        decision = solicitar_decision_supervisor()

        if decision == 'A':
            # Modificación en la estructura de memoria
            empleados[legajo]['dias_disponibles'] -= dias_solicitados
            
            # Persistencia inmediata en los archivos correspondientes
            guardar_empleados(empleados)
            registrar_solicitud(legajo, fecha_inicio, fecha_fin, dias_solicitados, "Aprobada")
            
            print(f"✔ Vacaciones confirmadas. Nuevo saldo de {empleado['nombre']}: {empleados[legajo]['dias_disponibles']} días.")
        else:
            registrar_solicitud(legajo, fecha_inicio, fecha_fin, dias_solicitados, "Rechazada por Supervisor")
            print("Solicitud rechazada por el supervisor.")

        # 6. Control del bucle general
        opcion = input("\n¿Desea realizar otra operación? (S/N): ").strip().upper()
        if opcion != 'S':
            continuar = False

    print("\nGracias por utilizar el Bot de Vacaciones NovaTech. ¡Hasta luego!")

if __name__ == "__main__":
    main()