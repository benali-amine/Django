from django.db import models

class Author(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    
    def __str__(self):
        return self.name

class Book(models.Model):
    title = models.CharField(max_length=200)
    summary = models.TextField(max_length=1000)
    # The ForeignKey links every Book to an Author
    author = models.ForeignKey(Author, on_delete=models.CASCADE)

    def __str__(self):
        return self.title