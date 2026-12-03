# SGA - Sistema de Gestión Académica

Proyecto final de Programación I, Universidad Libre Seccional Pereira
(Ingeniería de Sistemas, periodo 2026-1). Docente: Diana Carolina Romero Cárdenas.

## Integrantes
- Santiago Franco
- (compañero 2)
- (compañero 3)

## Descripción
Programa de consola en Python para gestionar estudiantes, docentes, cursos,
matrículas y calificaciones, con persistencia en MySQL.

## Conceptos aplicados
- Abstracción: clase abstracta `Persona`
- Encapsulamiento: atributos privados con getters/setters y validaciones
- Herencia: `Estudiante` y `Docente` heredan de `Persona`
- Polimorfismo: `mostrar_info()`
- Asociación (Curso-Docente), agregación (Gestores) y composición (Matricula-Calificacion)
- Patrón repositorio para MySQL

## Requisitos
- Python 3.10 o superior
- MySQL Server y MySQL Workbench

## Instalación
1. Clonar: `git clone https://github.com/Franco0703/sga-universidad-libre.git`
2. Instalar dependencias: `pip install mysql-connector-python python-dotenv pytest pylint`
3. Ejecutar `database/sga_universidad.sql` en MySQL Workbench.
4. Crear un archivo `.env` en la raíz: