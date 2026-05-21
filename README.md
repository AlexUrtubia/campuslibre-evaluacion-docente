# CampusLibre - Sistema de Evaluación Docente

Proyecto desarrollado para CampusLibre. La aplicación permite que estudiantes evalúen sus cursos inscritos al final del semestre, registrando una nota del 1 al 7 junto con un comentario obligatorio. También permite consultar promedios, reportes históricos y gráficos agrupados por carrera y semestre.

## Tecnologías utilizadas

* Angular
* Django
* Django REST Framework
* SQLite
* Docker
* Nginx
* Chart.js / ng2-charts

## Funcionalidades principales

* Visualización de cursos inscritos por estudiante.
* Evaluación de cursos con nota y comentario.
* Validación de nota entre 1 y 7.
* Comentario obligatorio en cada evaluación.
* Advertencia para cursos pendientes de evaluación.
* Cálculo de promedio por docente y curso.
* Listado de docentes con evaluación general.
* Búsqueda de cursos por nombre, código o docente.
* Filtros por carrera, semestre y promedio mínimo.
* Reportes históricos por año y semestre.
* Gráficos agrupados por carrera y semestre.
* Consumo de datos mediante API REST.

## Estructura del proyecto

```txt
campuslibre-evaluacion-docente/
├── backend/
│   ├── campuslibre/
│   ├── evaluation/
│   ├── manage.py
│   ├── requirements.txt
│   ├── Dockerfile
│   └── entrypoint.sh
│
├── frontend/
│   ├── src/
│   ├── package.json
│   ├── Dockerfile
│   └── nginx.conf
│
├── docker-compose.yml
├── .gitignore
└── README.md
```

## Ejecución local del backend

```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed
python manage.py runserver
```

Backend disponible en:

```txt
http://localhost:8000/api/
```

## Ejecución local del frontend

```bash
cd frontend
npm install
ng serve
```

Frontend disponible en:

```txt
http://localhost:4200
```

## Ejecución con Docker

Desde la raíz del proyecto:

```bash
docker compose up --build
```

Servicios disponibles:

```txt
Frontend: http://localhost:4200
Backend:  http://localhost:8000/api/
Admin:    http://localhost:8000/admin/
```

Al levantar el backend con Docker, se ejecutan automáticamente las migraciones, la carga de datos iniciales y el servidor Django.

## Endpoints principales

```txt
GET    /api/careers/
GET    /api/teachers/
GET    /api/courses/
GET    /api/courses/?search=web
GET    /api/enrollments/?student=1
POST   /api/evaluations/
GET    /api/reports/teachers/
GET    /api/reports/courses/
GET    /api/reports/career-semester/
GET    /api/reports/pending/?student=1
```

## Ejemplo de evaluación

```txt
POST /api/evaluations/
```

```json
{
  "enrollment": 3,
  "grade": 6,
  "comment": "Curso claro, con buenos ejemplos y actividades prácticas."
}
```

La nota debe estar entre 1 y 7, y el comentario no puede estar vacío.

## Datos iniciales

El proyecto incluye un comando para cargar datos de prueba:

```bash
python manage.py seed
```

Este comando crea carreras, estudiantes, docentes, cursos, inscripciones y evaluaciones de ejemplo.

## Consideraciones

Este proyecto corresponde a una versión mínima funcional desarrollada con fines académicos. Se priorizó una implementación simple, clara y ejecutable, enfocada en cumplir los requerimientos principales del sistema de evaluación docente.
