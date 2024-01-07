from django.db import models
from django.core.exceptions import ValidationError


def validate_title(value):
    if len(value.split()) < 2:
        raise ValidationError("O título deve conter pelo menos 2 palavras.")


class Category(models.Model):
    name = models.CharField(max_length=200, blank=False)

    def __str__(self):
        return self.name


class User(models.Model):
    name = models.CharField(max_length=200, blank=False)
    email = models.EmailField(max_length=200, blank=False)
    password = models.CharField(max_length=200, blank=False)
    role = models.CharField(max_length=200, blank=False)

    def __str__(self):
        return self.name


class News(models.Model):
    title = models.CharField(
        max_length=200, blank=False, validators=[validate_title]
    )
    content = models.TextField(blank=False)
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateField(blank=False)
    image = models.ImageField(upload_to="images/", blank=True, null=True)
    categories = models.ManyToManyField(Category)

    def __str__(self):
        return self.title
