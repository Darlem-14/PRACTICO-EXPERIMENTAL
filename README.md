Sistema de Gestión de Turnos de una Clínica
Guía de Prácticas #01 – Estructura de Datos
Universidad Estatal Amazónica
Período académico: octubre 2026 – abril 2027


1. Descripción del proyecto
Aplicación de consola desarrollada en Python para administrar los turnos de una clínica ficticia. Permite registrar pacientes, asignarles un día y horario de atención, visualizar los turnos, consultar información y generar un reporte de disponibilidad.

El proyecto corresponde al problema B. Turnos de pacientes de una clínica, propuesto en la Guía de Prácticas #01.
Para las pruebas académicas se deben utilizar datos ficticios. Esta aplicación es un ejercicio educativo y no está diseñada para administrar información clínica real.

2. Requisitos
- Python 3.10 o superior.
- Visual Studio Code u otro editor de código (opcional).
- No necesita instalar librerías externas.

3. Opciones del sistema
Al ejecutar el programa aparece un menú con las siguientes opciones:
- Registrar paciente y asignar turno: solicita cédula, nombres, edad, especialidad, día, hora, valor de consulta y si requiere atención prioritaria.
- Visualizar turnos registrados: muestra los pacientes y los datos de sus turnos.
- Consultar paciente: permite buscar por cédula, nombre o especialidad.
- Mostrar reporte de disponibilidad: presenta una matriz con los días y horarios, e indica los turnos disponibles y ocupados.
- Salir: finaliza la ejecución.

4. Estructuras de datos aplicadas
- Vector: la lista privada __pacientes almacena los objetos de tipo Paciente.
- Matriz: la lista bidimensional __matriz_turnos representa la disponibilidad. Las filas corresponden a los días de lunes a viernes y las columnas a los horarios configurados.
- Registro: cada objeto de la clase Paciente agrupa los datos de un paciente y su turno.
- Programación Orientada a Objetos: se implementan las clases Paciente y Clinica. Sus atributos se encapsulan y se accede a ellos mediante propiedades.

5. Validaciones y control de errores
El sistema verifica que:
- Los campos de texto no estén vacíos.
- La cédula contenga exactamente diez dígitos.
- La edad sea un número entero entre 1 y 120.
- El valor de la consulta sea numérico y mayor que cero.
- Las opciones de especialidad, día y horario estén dentro del rango disponible.
- La respuesta de atención prioritaria sea s o n.
- No se registre dos veces la misma cédula.
- No se asigne un turno que ya esté ocupado.

6. Tipos de datos utilizados
- Cédula 
- Nombres
- Edad 
- Especialidad 
- Código de especialidad 
- Día y hora 
- Valor de consulta 
- Atención prioritaria 