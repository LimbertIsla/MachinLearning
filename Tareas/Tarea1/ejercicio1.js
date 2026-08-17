const estudiantes = [
    "Alex Ayala", "Estefani Aguilar", "Elena Coa", "Juan Marcani",
    "Maria Lopez", "Pedro Gomez", "Ana Rojas", "Luis Mamani",
    "Carla Vega", "Moises Tito", "Sofia Choque", "Mario Quispe",
    "Paula Cruz", "Hugo Torrez", "Rosa Delgado", "Victor Paz",
    "Lucia Rivas", "Oscar Silva", "Sonia Lopez", "Beymar Choque"
];
const notas = [
    40, 60, 48, 49,
    85, 55, 30, 90,
    70, 45, 100, 20,
    65, 98, 50, 60,
    75, 48, 55, 80
];
function listado(estudiantes, notas) {
    const NotaAprobacion = 51;
    estudiantes.forEach((estudiante, index) => {
        const nota = notas[index];
        let estado;
        if (nota >= NotaAprobacion) {
            estado = "Aprobado";
        } else {
            estado = "Reprobado";
        }
        console.log(`${estudiante.padEnd(18, " ")} ${String(nota).padEnd(3, " ")} ${estado}`);
    });
}
function EstudiantesConChances(estudiantes, notas) {
    console.log("Estudiantes con notas entre 48 y 50 ");
    estudiantes.forEach((estudiante, index) => {
        const nota = notas[index];
        if (nota >= 48 && nota <= 50) {
            console.log(`${estudiante.padEnd(18, " ")} ${nota}`);
        }
    });
}
function DosMejoresNotas(notas) {
    let mejor = -1;
    let SegundaMejor = -1;
    for (const nota of notas) {
        if (nota > mejor) {
            SegundaMejor = mejor;
            mejor = nota;
        } else if (nota > SegundaMejor && nota < mejor) {
            SegundaMejor = nota;
        }
    }
    return [mejor, SegundaMejor];
}
listado(estudiantes, notas);
console.log("-".repeat(35));
EstudiantesConChances(estudiantes, notas);
console.log("-".repeat(35));
const [mejor, SegundaMejor] = DosMejoresNotas(notas);
console.log(`Mejor nota ${mejor}, Segunda Mejor nota ${SegundaMejor}`);