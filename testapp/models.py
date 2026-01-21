# models.py
from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=100)
    author = models.CharField(max_length=50)
    published_date = models.DateField()

    def __str__(self):
        return self.title


class Student(models.Model):
    username = models.CharField(max_length=100, unique=True)  # уникалдуу логин
    password = models.CharField(max_length=100)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    birth_year = models.IntegerField()
    school = models.CharField(max_length=200)
    grade = models.CharField(max_length=20)
    phone = models.CharField(max_length=20)

    # География
    oblast = models.CharField(max_length=50)  # область
    rayon = models.CharField(max_length=50)  # район
    ayyl = models.CharField(max_length=50)  # айыл

    paid = models.BooleanField(default=False)
    score = models.IntegerField(default=0)
    email = models.EmailField(max_length=100, blank=True, null=True)  # кошумча талаа

    def __str__(self):
        return f"{self.last_name} {self.first_name}"


class Subject(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name



class Question(models.Model):
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    text = models.CharField(max_length=255)
    option1 = models.CharField(max_length=100)
    option2 = models.CharField(max_length=100)
    option3 = models.CharField(max_length=100)
    correct = models.IntegerField()  # 1, 2 же 3

    def __str__(self):
        return self.text