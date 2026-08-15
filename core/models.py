from django.db import models

# Create your models here.


class Musiqa(models.Model):
    nomi = models.CharField( max_length=50)
    ijrochi = models.CharField( max_length=50)
    janr = models.CharField( max_length=50)
    chiqarilgan_yil = models.DateField( auto_now=False, auto_now_add=False)
    davomiyligi = models.SmallIntegerField()
    reyting = models.DecimalField(max_digits=5, decimal_places=2)
    plus_18 = models.BooleanField()