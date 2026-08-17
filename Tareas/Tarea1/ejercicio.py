#Cree 2 lista de 20 estudiantes y 20 notas
estudiantes = [
    "Alex Ayala", "Estefani Aguilar", "Elena Coa", "Juan Marcani",
    "Maria Lopez", "Pedro Gomez", "Ana Rojas", "Luis Mamani",
    "Carla Vega", "Moises Tito", "Sofia Choque", "Mario Quispe",
    "Paula Cruz", "Hugo Torrez", "Rosa Delgado", "Victor Paz",
    "Lucia Rivas", "Oscar Silva", "Sonia Lopez", "Beymar Choque"
]
notas = [
    40, 60, 48, 49,
    85, 55, 30, 90,
    70, 45, 100, 20,
    65, 98, 50, 60,
    75, 48, 55, 80
]
#Cree la funcion listado para que  define 51 como la nota mínima para aprobar y utiliza zip() para recorrer al mismo tiempo cada estudiante 
#con su respectiva calificacion en cada vuelta evalua si la nota es mayor o igual a 51 para asignarle el estado de "Aprobado" o "Reprobado"
#y finalmente imprime el nombre y la nota y su estado con un formato de espacios alineados para que se muestre como una tabla ordenada en la consola.
def listado(estudiantes, notas):
    NotaAprobacion = 51
    for estudiante, nota in zip(estudiantes, notas):
        if nota >= NotaAprobacion:
            estado = "Aprobado"
        else:
            estado = "Reprobado"
        print(f"{estudiante:<18} {nota:<3} {estado}")
#Cree la funcion EstudiantesConChances que lo que hace es imprimir un encabezado y recorre a los alumnos junto con sus notas usando zip(),
#mostrando unicamente a aquellos cuya calificación está entre 48 y 50 junto con su puntaje alineado.
def EstudiantesConChances(estudiantes, notas):
    print("Estudiantes con notas entre 48 y 50 ")
    for estudiante, nota in zip(estudiantes, notas):
        if 48 <= nota <= 50:
            print(f"{estudiante:<18} {nota}")
#Cree la funcion DosMejoresNotas inicializando dos variables en -1 y recorriendo la lista con un bucle for mediante condiciones if y elif comparo cada nota
#si supera al puntaje mas alto desplazo el valor y actualizo la mejor, si solo supera a la segunda actualizo la segunda mejor, devolviendo al final las dos notas mas altas
def DosMejoresNotas(notas):
    mejor = SegundaMejor = -1
    for nota in notas:
        if nota > mejor:
            SegundaMejor = mejor
            mejor = nota
        elif SegundaMejor < nota < mejor:
            SegundaMejor = nota
    return mejor, SegundaMejor
#Este bloque ejecuta el programa en orden,primero muestra la tabla con todos los estudiantes y su estado (aprobado o reprobado) luego lista a los alumnos con opción a aprobar (notas entre 48 y 50)
#  y por ultimo calcula e imprime las dos calificaciones mas altas, usando lineas divisorias (---) para separar cada sección.
listado(estudiantes, notas)
print("-" * 35)
EstudiantesConChances(estudiantes, notas)
print("-" * 35)
mejor, SegundaMejor = DosMejoresNotas(notas)
print(f"Mejor nota {mejor}, Segunda Mejor nota {SegundaMejor}")