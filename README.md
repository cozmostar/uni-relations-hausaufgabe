# University System – Django Relations

Homework project for modeling a university system with Django.

## Contents

- `models.py` – Django models with the required relationships
- `uni_relations_er_diagram.excalidraw` – ER diagram as an Excalidraw file
- `uni_relations_er_diagram.png` – ER diagram image preview

## Modeled relationships

- Student ↔ StudentCard: 1:1 (`OneToOneField`)
- Professor → Courses: 1:n (`ForeignKey`, `SET_NULL` if the professor is deleted)
- Course ↔ Students: m:n (`ManyToManyField`)
- Course ↔ CourseDescription: 1:1 (`OneToOneField`)
- Semester → Courses: 1:n (`ForeignKey`, `CASCADE` if the semester is deleted)

## Models

- `Student`
- `StudentCard`
- `Professor`
- `Semester`
- `Course`
- `CourseDescription`
