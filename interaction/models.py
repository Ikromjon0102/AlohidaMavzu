from django.db import models

class Contact(models.Model):
    THEME_CHOICES = (
        ('suggestion', 'Taklif'),
        ('cooperation', 'Hamkorlik'),
        ('question', 'Savol'),
        ('other', 'Boshqa'),
    )

    full_name = models.CharField(max_length=100, verbose_name="Ism Familiya")
    phone = models.CharField(max_length=20, verbose_name="Telefon")
    email = models.EmailField(blank=True, null=True)
    subject = models.CharField(max_length=50, choices=THEME_CHOICES, default='suggestion', verbose_name="Murojaat turi")
    message = models.TextField(verbose_name="Xabar matni")
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False, verbose_name="O'qildi")

    class Meta:
        verbose_name = "Murojaat"
        verbose_name_plural = "Murojaatlar"

    def __str__(self):
        return f"{self.full_name} - {self.subject}"