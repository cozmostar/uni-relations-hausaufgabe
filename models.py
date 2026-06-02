from django.db import models


class Student(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)

    def __str__(self) -> str:
        return f"{self.first_name} {self.last_name}"


class StudentCard(models.Model):
    student = models.OneToOneField(
        Student,
        on_delete=models.CASCADE,
        related_name="student_card",
    )
    card_number = models.CharField(max_length=50, unique=True)
    issued_at = models.DateField()

    def __str__(self) -> str:
        return f"Student card {self.card_number} for {self.student}"


class Professor(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)

    def __str__(self) -> str:
        return f"Prof. {self.first_name} {self.last_name}"


class Semester(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self) -> str:
        return self.name


class Course(models.Model):
    title = models.CharField(max_length=200)
    professor = models.ForeignKey(
        Professor,
        on_delete=models.SET_NULL,
        related_name="courses",
        null=True,
        blank=True,
    )
    students = models.ManyToManyField(
        Student,
        related_name="courses",
        blank=True,
    )
    semester = models.ForeignKey(
        Semester,
        on_delete=models.CASCADE,
        related_name="courses",
    )

    def __str__(self) -> str:
        return self.title


class CourseDescription(models.Model):
    course = models.OneToOneField(
        Course,
        on_delete=models.CASCADE,
        related_name="description",
    )
    text = models.TextField()

    def __str__(self) -> str:
        return f"Description for {self.course.title}"
