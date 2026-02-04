from django.db import models

class Talaba(models.Model):
    ism=models.CharField(max_length=200)
    guruhi=models.CharField(max_length=200)
    kurs=models.PositiveIntegerField(default=1)
    kitobsoni=models.PositiveIntegerField(default=1)

    def __str__(self):
        return self.ism

class Muallif(models.Model):
    JINS=(
        ("Ayol", 'Ayol'),
        ("Erkak", 'Erkak'),
    )
    ism=models.CharField(max_length=200)
    jins=models.CharField(choices=JINS,max_length=200)
    t_sana=models.DateField(blank=True, null=True)
    kitobson=models.PositiveIntegerField(default=1)
    def __str__(self):
        return self.ism
class Kitob(models.Model):
    nomi=models.CharField(max_length=200)
    janr=models.CharField(max_length=200)
    sahifa=models.PositiveIntegerField()
    muallif=models.ForeignKey(Muallif, on_delete=models.CASCADE)

    def __str__(self):
        return self.nomi
class Kutibxonachi(models.Model):
    ism=models.CharField(max_length=200)
    ish_vaqti=models.TimeField(blank=True, null=True)

    def __str__(self):
        return self.ism
class Record(models.Model):
    talaba=models.ForeignKey(Talaba, on_delete=models.CASCADE)
    kitob=models.ForeignKey(Kitob, on_delete=models.CASCADE)
    kutibxonachi=models.ForeignKey(Kutibxonachi, on_delete=models.CASCADE)
    olingan_sana=models.DateField(auto_now_add=True, null=True)
    qaytarilgan_sana=models.DateField(blank=True, null=True)
    def __str__(self):
        return f"{self.talaba.ism}....{self.kitob.nomi}"


