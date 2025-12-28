import os
from django.core.management.base import BaseCommand
from googleapiclient.discovery import build
import isodate
from django.utils.text import slugify
from content.models import Video
from django.utils import timezone
from decouple import config

# Google Cloud Console dan olgan API KEY ingizni shu yerga qo'ying
YOUTUBE_API_KEY = 'AIzaSyCrOhxiwF62GM8hqRG9uN6GNXKu0Prgc8Y'
CHANNEL_ID = 'UCoWnSup-1J9r26_E0S5nLBQ'  # Alohida Mavzu kanalining ID si (yoki username orqali topsa ham bo'ladi)


class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        # .env dan o'qiymiz
        api_key = YOUTUBE_API_KEY
        channel_id = CHANNEL_ID


        help = 'YouTube dan faqat UZUN videolarni (epizodlarni) tortib olish'

        # API Client
        youtube = build('youtube', 'v3', developerKey=api_key)

        self.stdout.write("YouTube dan uzun videolar qidirilmoqda...")

        # 1-QADAM: "Search" orqali faqat UZUN videolarni ID sini olish
        # videoDuration='long' -> Bu parametr 20 daqiqadan uzun videolarni anglatadi.
        # Bu Shorts va kichik roliklarni 100% olib tashlaydi.
        search_response = youtube.search().list(
            part='snippet',
            channelId=channel_id,
            type='video',
            videoDuration='long',  # <--- ENG MUHIM JOYI SHU
            order='date',  # Eng yangilari birinchi
            maxResults=50  # Oxirgi 50 ta katta epizod
        ).execute()

        video_ids = []
        for item in search_response['items']:
            video_ids.append(item['id']['videoId'])

        if not video_ids:
            self.stdout.write(self.style.WARNING("Hech qanday uzun video topilmadi."))
            return

        # 2-QADAM: Topilgan videolarning to'liq statistikasi (Views, Duration) ni olish
        # Search o'zi statistika bermaydi, shuning uchun IDs bilan qayta so'raymiz
        video_response = youtube.videos().list(
            part='snippet,statistics,contentDetails',
            id=','.join(video_ids)
        ).execute()

        for item in video_response['items']:
            vid_id = item['id']
            title = item['snippet']['title']
            description = item['snippet']['description']
            pub_date = item['snippet']['publishedAt']

            # Davomiylikni o'qiymiz (Baribir tekshirib qo'ygan yaxshi)
            duration_iso = item['contentDetails']['duration']
            duration_obj = isodate.parse_duration(duration_iso)

            # Agar formatlash kerak bo'lsa
            duration = str(duration_obj)

            # Unique Slug yasash
            base_slug = slugify(title)
            if not base_slug: base_slug = "video"
            unique_slug = f"{base_slug}-{vid_id}"

            views = int(item['statistics'].get('viewCount', 0))
            youtube_url = f"https://www.youtube.com/watch?v={vid_id}"

            # Bazaga yozish (Update or Create)
            video, created = Video.objects.update_or_create(
                youtube_id=vid_id,
                defaults={
                    'title': title,
                    'slug': unique_slug,
                    'youtube_url': youtube_url,
                    'description': description,
                    'views_count': views,
                    'duration': duration,
                    'published_at': pub_date,
                    'is_published': True
                }
            )

            if created:
                self.stdout.write(self.style.SUCCESS(f"Yangi epizod: {title}"))
            else:
                self.stdout.write(f"Yangilandi: {title}")

        self.stdout.write(self.style.SUCCESS("Barcha uzun videolar muvaffaqiyatli yuklandi!"))