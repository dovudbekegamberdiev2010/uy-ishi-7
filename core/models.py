from django.db import models

# Create your models here.
class Car(models.Model):
    modeli = models.CharField(max_length=100)
    markasi = models.CharField(max_length=100)
    narxi = models.DecimalField(max_digits=19, decimal_places=2)
    ishlab_chiqarilgan_yili = models.IntegerField()
    yurgan_masofasi = models.DecimalField(max_digits=10, decimal_places=2)
    yoqilgi_turi = models.CharField(max_length=100)
    izohi = models.CharField(max_length=500)
    yaratilgan_vaqti = models.DateTimeField(auto_now_add=True)