# Universitätssystem – Django Relations

Hausaufgabe zur Modellierung eines Universitätssystems mit Django.

## Inhalt

- `models.py` – Django-Modelle mit den passenden Relationen
- `uni_relations_er_diagram.excalidraw` – ER-Diagramm als Excalidraw-Datei
- `uni_relations_er_diagram.png` – ER-Diagramm als Bildvorschau

## Abgebildete Beziehungen

- Student ↔ Studentenausweis: 1:1 (`OneToOneField`)
- Professor → Kurse: 1:n (`ForeignKey`)
- Kurs ↔ Studenten: m:n (`ManyToManyField`)
- Kurs ↔ Kursbeschreibung: 1:1 (`OneToOneField`)
- Semester → Kurse: 1:n (`ForeignKey`)

## Modelle

- `Student`
- `Studentenausweis`
- `Professor`
- `Semester`
- `Kurs`
- `Kursbeschreibung`
