from django.db import models

# Create your models here.


class Post(models.Model):
    title=models.CharField(max_length=200)
    content=models.TextField()
    author=models.CharField(max_length=100)
    created_at=models.DateTimeField(auto_now_add=True)
    pic=models.ImageField(upload_to='images/',default='images/default/nature.jpg',blank=True,null=True)


    def __str__(self):
        return f"{self.title} {self.author}"