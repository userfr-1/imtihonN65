from django.db import models

# Create your models here.
class Viloyat(models.Model):
    title = models.CharField(max_length=100)
    hokim = models.CharField(max_length=100)
    aholi_soni = models.IntegerField()

    def __str__(self):
        return self.title

class Tuman(models.Model):
    title = models.CharField(max_length=100)
    hokim = models.CharField(max_length=100)
    aholi_soni = models.IntegerField()
    viloyat = models.ForeignKey(Viloyat,on_delete=models.CASCADE)

    def __str__(self):
        return self.title

class Qishloq(models.Model):
    title = models.CharField(max_length=100)
    manzil = models.CharField(max_length=100)
    aholi_soni = models.IntegerField()
    mahallalar_soni = models.IntegerField()
    tuman = models.ForeignKey(Tuman,on_delete=models.CASCADE)

    def __str__(self):
        return self.title


