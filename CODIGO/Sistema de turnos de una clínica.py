
"""
SISTEMA DE GESTIÓN DE TURNOS DE UNA CLÍNICA
Guía de Prácticas #01 - Estructura de Datos
Universidad Estatal Amazónica

Estructuras utilizadas:
- Vector: lista de pacientes.
- Matriz: disponibilidad de turnos.
- Registro: clase Paciente.
- POO: clases Paciente y Clinica.
"""

# ==========================================
# CLASE PACIENTE
# ==========================================

class Paciente:

    def __init__(self, cedula, nombres, edad, especialidad,
                 codigo_especialidad, dia, hora,
                 valor_consulta, atencion_prioritaria):

        self.__cedula = cedula
        self.__nombres = nombres
        self.__edad = edad
        self.__especialidad = especialidad
        self.__codigo_especialidad = codigo_especialidad
        self.__dia = dia
        self.__hora = hora
        self.__valor_consulta = valor_consulta
        self.__atencion_prioritaria = atencion_prioritaria

    @property
    def cedula(self):
        return self.__cedula

    @property
    def nombres(self):
        return self.__nombres

    @property
    def edad(self):
        return self.__edad

    @property
    def especialidad(self):
        return self.__especialidad

    @property
    def codigo_especialidad(self):
        return self.__codigo_especialidad

    @property
    def dia(self):
        return self.__dia

    @property
    def hora(self):
        return self.__hora

    @property
    def valor_consulta(self):
        return self.__valor_consulta

    @property
    def atencion_prioritaria(self):
        return self.__atencion_prioritaria


# ==========================================
# CLASE CLINICA
# ==========================================

class Clinica:

    DIAS = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]

    HORARIOS = ["08:00", "09:00", "10:00",
                "11:00", "14:00", "15:00"]

    ESPECIALIDADES = [
        "Medicina general",
        "Pediatría",
        "Cardiología",
        "Odontología",
        "Dermatología"
    ]

    def __init__(self):

        # VECTOR: almacena los pacientes registrados.
        self.__pacientes = []

        # MATRIZ: organiza los turnos por día y horario.
        self.__matriz_turnos = [
            ["Disponible" for _ in self.HORARIOS]
            for _ in self.DIAS
        ]

    def _buscar_indice_dia(self, dia):

        for i in range(len(self.DIAS)):
            if self.DIAS[i].lower() == dia.lower():
                return i

        return -1

    def _buscar_indice_hora(self, hora):

        for i in range(len(self.HORARIOS)):
            if self.HORARIOS[i] == hora:
                return i

        return -1

    # REGISTRAR PACIENTE

    def registrar_paciente(self, paciente):

        if any(p.cedula == paciente.cedula
               for p in self.__pacientes):

            raise ValueError(
                "Ya existe un paciente registrado con esa cédula."
            )

        fila = self._buscar_indice_dia(paciente.dia)
        columna = self._buscar_indice_hora(paciente.hora)

        if fila == -1 or columna == -1:
            raise ValueError(
                "El día o el horario seleccionado no es válido."
            )

        if self.__matriz_turnos[fila][columna] != "Disponible":

            raise ValueError(
                "Ese turno ya está ocupado. Seleccione otro horario."
            )

        self.__pacientes.append(paciente)

        self.__matriz_turnos[fila][columna] = "Ocupado"

        return True

    # VISUALIZAR TURNOS

    def visualizar_turnos(self):

        if not self.__pacientes:
            print("\nNo existen turnos registrados.")
            return

        print("\n" + "=" * 112)
        print("LISTADO DE TURNOS REGISTRADOS")
        print("=" * 112)

        for numero, p in enumerate(self.__pacientes, start=1):

            prioridad = "Sí" if p.atencion_prioritaria else "No"

            print(
                f"{numero}. Cédula: {p.cedula} | "
                f"Paciente: {p.nombres} | "
                f"Edad: {p.edad} | "
                f"Especialidad: {p.especialidad} | "
                f"Día: {p.dia} | "
                f"Hora: {p.hora} | "
                f"Consulta: ${p.valor_consulta:.2f} | "
                f"Prioritaria: {prioridad}"
            )

        print("=" * 112)

    # CONSULTAR PACIENTE

    def consultar_paciente(self, criterio, valor):

        encontrados = []

        for paciente in self.__pacientes:

            if criterio == "cedula" and paciente.cedula == valor:
                encontrados.append(paciente)

            elif criterio == "nombre" and valor.lower() in paciente.nombres.lower():
                encontrados.append(paciente)

            elif criterio == "especialidad" and valor.lower() == paciente.especialidad.lower():
                encontrados.append(paciente)

        if not encontrados:
            print("\nNo se encontraron pacientes con ese criterio.")
            return

        print("\nRESULTADO DE LA CONSULTA")

        for p in encontrados:

            print(
                f"Cédula: {p.cedula} | "
                f"Nombre: {p.nombres} | "
                f"Especialidad: {p.especialidad} | "
                f"{p.dia} a las {p.hora}"
            )

    # REPORTE DE DISPONIBILIDAD

    def mostrar_reporte(self):

        print("\n" + "=" * 76)
        print("REPORTE DE DISPONIBILIDAD DE TURNOS")
        print("=" * 76)

        print(f"{'Día':<15}", end="")

        for hora in self.HORARIOS:
            print(f"{hora:<10}", end="")

        print()
        print("-" * 76)

        disponibles_total = 0
        ocupados_total = 0

        for i, dia in enumerate(self.DIAS):

            print(f"{dia:<15}", end="")

            for j in range(len(self.HORARIOS)):

                estado = self.__matriz_turnos[i][j]

                if estado == "Disponible":
                    disponibles_total += 1
                    simbolo = "Libre"

                else:
                    ocupados_total += 1
                    simbolo = "Ocupado"

                print(f"{simbolo:<10}", end="")

            print()

        total = disponibles_total + ocupados_total

        porcentaje = (
            (disponibles_total / total) * 100
            if total else 0
        )

        print("-" * 76)
        print(f"Turnos disponibles: {disponibles_total}")
        print(f"Turnos ocupados:    {ocupados_total}")
        print(f"Total de turnos:    {total}")
        print(f"Disponibilidad:     {porcentaje:.2f}%")
        print("=" * 76)

    # MENÚ PRINCIPAL

    def mostrar_menu(self):

        print("\n========== SISTEMA DE TURNOS DE LA CLÍNICA ==========")
        print("1. Registrar paciente y asignar turno")
        print("2. Visualizar turnos registrados")
        print("3. Consultar paciente")
        print("4. Mostrar reporte de disponibilidad")
        print("5. Salir")
        print("=====================================================")

    def cantidad_pacientes(self):
        return len(self.__pacientes)


# ==========================================
# FUNCIONES DE VALIDACIÓN
# ==========================================

def solicitar_texto(mensaje):

    texto = input(mensaje).strip()

    if not texto:
        raise ValueError("Este campo no puede quedar vacío.")

    return texto


def solicitar_entero(mensaje, minimo, maximo):

    try:
        numero = int(input(mensaje).strip())

    except ValueError:
        raise ValueError(
            "Debe ingresar un número entero válido."
        )

    if numero < minimo or numero > maximo:

        raise ValueError(
            f"El valor debe estar entre {minimo} y {maximo}."
        )

    return numero


def solicitar_real(mensaje, minimo):

    try:
        numero = float(
            input(mensaje).strip().replace(",", ".")
        )

    except ValueError:
        raise ValueError(
            "Debe ingresar un valor numérico válido."
        )

    if numero < minimo:
        raise ValueError(
            f"El valor debe ser igual o mayor que {minimo}."
        )

    return numero


# ==========================================
# REGISTRO DESDE EL MENÚ
# ==========================================

def registrar_desde_consola(clinica):

    print("\n--- REGISTRO DE PACIENTE ---")

    cedula = solicitar_texto("Cédula (10 dígitos): ")

    if not cedula.isdigit() or len(cedula) != 10:

        raise ValueError(
            "La cédula debe contener exactamente 10 dígitos."
        )

    nombres = solicitar_texto("Nombres y apellidos: ")

    edad = solicitar_entero(
        "Edad (1 a 120): ", 1, 120
    )

    print("\nEspecialidades:")

    for i, especialidad in enumerate(
        Clinica.ESPECIALIDADES, start=1
    ):

        print(f"{i}. {especialidad}")

    opcion_especialidad = solicitar_entero(
        "Seleccione especialidad: ",
        1,
        len(Clinica.ESPECIALIDADES)
    )

    especialidad = Clinica.ESPECIALIDADES[
        opcion_especialidad - 1
    ]

    print("\nDías disponibles:")

    for i, dia in enumerate(Clinica.DIAS, start=1):
        print(f"{i}. {dia}")

    opcion_dia = solicitar_entero(
        "Seleccione día: ", 1, len(Clinica.DIAS)
    )

    dia = Clinica.DIAS[opcion_dia - 1]

    print("\nHorarios disponibles:")

    for i, hora in enumerate(Clinica.HORARIOS, start=1):
        print(f"{i}. {hora}")

    opcion_hora = solicitar_entero(
        "Seleccione horario: ", 1, len(Clinica.HORARIOS)
    )

    hora = Clinica.HORARIOS[opcion_hora - 1]

    valor_consulta = solicitar_real(
        "Valor de la consulta ($): ", 0.01
    )

    respuesta = solicitar_texto(
        "¿Atención prioritaria? (s/n): "
    ).lower()

    if respuesta not in ("s", "n"):

        raise ValueError(
            "Responda únicamente s o n."
        )

    atencion_prioritaria = respuesta == "s"

    # Tipo carácter: inicial de la especialidad.
    codigo_especialidad = especialidad[0].upper()

    paciente = Paciente(
        cedula,
        nombres,
        edad,
        especialidad,
        codigo_especialidad,
        dia,
        hora,
        valor_consulta,
        atencion_prioritaria
    )

    clinica.registrar_paciente(paciente)

    print(
        "\n¡Paciente registrado y turno asignado correctamente!"
    )


# ==========================================
# FUNCIÓN PRINCIPAL
# ==========================================

def ejecutar():

    clinica = Clinica()

    while True:

        clinica.mostrar_menu()

        opcion = input(
            "Seleccione una opción (1-5): "
        ).strip()

        try:

            if opcion == "1":

                registrar_desde_consola(clinica)

            elif opcion == "2":

                clinica.visualizar_turnos()

            elif opcion == "3":

                print("\nConsultar por:")
                print("1. Cédula")
                print("2. Nombre")
                print("3. Especialidad")

                criterio_opcion = solicitar_entero(
                    "Seleccione criterio: ", 1, 3
                )

                criterios = [
                    "cedula",
                    "nombre",
                    "especialidad"
                ]

                valor = solicitar_texto(
                    "Ingrese el dato que desea buscar: "
                )

                clinica.consultar_paciente(
                    criterios[criterio_opcion - 1],
                    valor
                )

            elif opcion == "4":

                clinica.mostrar_reporte()

            elif opcion == "5":

                print(
                    f"\nPrograma finalizado. "
                    f"Turnos registrados: {clinica.cantidad_pacientes()}"
                )

                break

            else:

                print(
                    "\nOpción inválida. Seleccione un número del 1 al 5."
                )

        except ValueError as error:

            print(f"\nError de validación: {error}")

        except (KeyboardInterrupt, EOFError):

            print("\nEjecución interrumpida por el usuario.")
            break


# ==========================================
# INICIO DEL PROGRAMA
# ==========================================

if __name__ == "__main__":
    ejecutar()
