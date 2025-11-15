from django.db import models

# Create your models here.

class NewsCategory(models.Model):
    category_name = models.CharField(max_length=32, verbose_name='Название категории')
    added_date = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.category_name

class News(models.Model):
    product_name = models.CharField(max_length=128, verbose_name='Название')
    product_des = models.TextField(verbose_name='Описание')

    def __str__(self):
        return self.product_name