from django.db import models

from django.db import models


class Teacher(models.Model):
    full_name = models.CharField(max_length=100)
    subject = models.CharField(max_length=100)

    def __str__(self):
        return self.full_name


class Class(models.Model):
    name = models.CharField(max_length=50)
    description = models.TextField(blank=True)
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE, related_name="classes")

    def __str__(self):
        return self.name


class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    school_class = models.ForeignKey(Class, on_delete=models.CASCADE, related_name="books")

    def __str__(self):
        return self.title


class Audio(models.Model):
    title = models.CharField(max_length=200)
    page_number = models.IntegerField()
    audio_file = models.FileField(upload_to="audios/")
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name="audios")

    def __str__(self):
        return f"{self.book.title} - {self.title}"

