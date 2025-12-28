from django.db import models
from experts.models import Expert
import re


class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="Mavzu nomi")
    slug = models.SlugField(unique=True)
    icon = models.ImageField(upload_to='categories/', blank=True, null=True, verbose_name="Ikonka")
    description = models.TextField(blank=True)

    class Meta:
        verbose_name = "Mavzu"
        verbose_name_plural = "Mavzular"

    def __str__(self):
        return self.name


class Video(models.Model):
    title = models.CharField(max_length=255, verbose_name="Video sarlovhasi")
    slug = models.SlugField(unique=True)
    youtube_url = models.URLField(verbose_name="YouTube linki")
    description = models.TextField(verbose_name="Video haqida batafsil")
    youtube_id = models.CharField(max_length=20, unique=True, blank=True, null=True)  # Yangi maydon
    # Relationships
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, related_name='videos',
                                 verbose_name="Mavzu")
    experts = models.ManyToManyField(Expert, related_name='videos', verbose_name="Mutaxassislar")

    # Stats & Info
    views_count = models.PositiveIntegerField(default=0, verbose_name="Ko'rishlar soni")
    duration = models.CharField(max_length=10, help_text="Masalan: 45:20", verbose_name="Davomiyligi")
    published_at = models.DateTimeField(verbose_name="Nashr qilingan vaqt")
    created_at = models.DateTimeField(auto_now_add=True)

    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ['-published_at']
        verbose_name = "Video Epizod"
        verbose_name_plural = "Video Epizodlar"

    def __str__(self):
        return self.title

    @property
    def get_youtube_id(self):
        # Oddiy regex orqali YouTube ID ni ajratib olish (embed qilish uchun kerak)
        regex = r'(?:https?:\/\/)?(?:www\.)?(?:youtube\.com\/(?:[^\/\n\s]+\/\S+\/|(?:v|e(?:mbed)?)\/|\S*?[?&]v=)|youtu\.be\/)([a-zA-Z0-9_-]{11})'
        match = re.search(regex, self.youtube_url)
        return match.group(1) if match else None

    @property
    def thumbnail_url(self):
        video_id = self.get_youtube_id
        if video_id:
            return f"https://img.youtube.com/vi/{video_id}/mqdefault.jpg"
        return ""

    def save(self, *args, **kwargs):
        # Save qilishdan oldin URL dan ID ni ajratib olamiz (agar ID yo'q bo'lsa)
        if not self.youtube_id and self.youtube_url:
            regex = r'(?:v=|\/)([0-9A-Za-z_-]{11}).*'
            match = re.search(regex, self.youtube_url)
            if match:
                self.youtube_id = match.group(1)
        super().save(*args, **kwargs)