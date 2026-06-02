from django.db import models


class Student(models.Model):
    vorname = models.CharField(max_length=100)
    nachname = models.CharField(max_length=100)
    email = models.EmailField(unique=True)

    def __str__(self) -> str:
        return f"{self.vorname} {self.nachname}"


class Studentenausweis(models.Model):
    student = models.OneToOneField(
        Student,
        on_delete=models.CASCADE,
        related_name="studentenausweis",
    )
    ausweisnummer = models.CharField(max_length=50, unique=True)
    ausgestellt_am = models.DateField()

    def __str__(self) -> str:
        return f"Studentenausweis {self.ausweisnummer} von {self.student}"


class Professor(models.Model):
    vorname = models.CharField(max_length=100)
    nachname = models.CharField(max_length=100)
    email = models.EmailField(unique=True)

    def __str__(self) -> str:
        return f"Prof. {self.vorname} {self.nachname}"


class Semester(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self) -> str:
        return self.name


class Kurs(models.Model):
    titel = models.CharField(max_length=200)
    professor = models.ForeignKey(
        Professor,
        on_delete=models.SET_NULL,
        related_name="kurse",
        null=True,
        blank=True,
    )
    studenten = models.ManyToManyField(
        Student,
        related_name="kurse",
        blank=True,
    )
    semester = models.ForeignKey(
        Semester,
        on_delete=models.CASCADE,
        related_name="kurse",
    )

    def __str__(self) -> str:
        return self.titel


class Kursbeschreibung(models.Model):
    kurs = models.OneToOneField(
        Kurs,
        on_delete=models.CASCADE,
        related_name="beschreibung",
    )
    text = models.TextField()

    def __str__(self) -> str:
        return f"Beschreibung zu {self.kurs.titel}"
