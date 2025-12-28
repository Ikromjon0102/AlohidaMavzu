from django.db import models


class Expert(models.Model):
    full_name = models.CharField(max_length=255, verbose_name="To'liq ismi")
    slug = models.SlugField(unique=True, verbose_name="URL manzil")
    profession = models.CharField(max_length=255, verbose_name="Kasbi/Unvoni")
    image = models.ImageField(upload_to='experts/', verbose_name="Rasmi")
    bio = models.TextField(blank=True, verbose_name="Qisqacha bio")

    # Ijtimoiy tarmoqlar (ixtiyoriy)
    instagram = models.URLField(blank=True, null=True)
    telegram = models.URLField(blank=True, null=True)

    class Meta:
        verbose_name = "Mutaxassis"
        verbose_name_plural = "Mutaxassislar"

    def __str__(self):
        return self.full_name