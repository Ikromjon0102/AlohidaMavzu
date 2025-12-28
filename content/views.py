from django.shortcuts import render, get_object_or_404
from .models import Video, Category
from experts.models import Expert


def home(request):
    """Bosh sahifa"""
    # Eng so'nggi 6 ta video
    latest_videos = Video.objects.filter(is_published=True).order_by('-published_at')[:6]
    # Barcha mavzular
    categories = Category.objects.all()
    # Tasodifiy 4 ta ekspert (yoki muhimlari)
    experts = Expert.objects.all()[:4]

    context = {
        'latest_videos': latest_videos,
        'categories': categories,
        'experts': experts,
    }
    return render(request, 'home.html', context)


def video_list(request):
    """Barcha videolar sahifasi (Filterlar bilan)"""
    category_slug = request.GET.get('category')
    videos = Video.objects.filter(is_published=True).order_by('-published_at')

    if category_slug:
        videos = videos.filter(category__slug=category_slug)

    categories = Category.objects.all()

    context = {
        'videos': videos,
        'categories': categories,
        'active_category': category_slug,
    }
    return render(request, 'content/video_list.html', context)


def video_detail(request, slug):
    """Video ichki sahifasi (Player bilan)"""
    video = get_object_or_404(Video, slug=slug, is_published=True)

    # Videoni ko'rishlar sonini oshirish (oddiy usul)
    # Productionda bu ishni Redis yoki sessiya orqali qilish kerak (spamni oldini olish uchun)
    video.views_count += 1
    video.save(update_fields=['views_count'])

    # O'xshash videolar (shu mavzudagi)
    related_videos = Video.objects.filter(
        category=video.category,
        is_published=True
    ).exclude(id=video.id)[:4]

    context = {
        'video': video,
        'related_videos': related_videos,
    }
    return render(request, 'content/video_detail.html', context)