from django.shortcuts import render, get_object_or_404
from .models import ArtProject, Fanfic, Video, SiteSettings

def home(request):
    arts = ArtProject.objects.all().order_by('order', '-created_at')
    fanfics = Fanfic.objects.all().order_by('-created_at')
    videos = Video.objects.all()
    
    # Пытаемся получить настройки, если их нет — создаем стандартные
    settings_obj = SiteSettings.objects.first()
    if not settings_obj:
        settings_obj = SiteSettings() # Создаст пустышку, если в базе пусто

    return render(request, 'index.html', {
        'arts': arts,
        'fanfics': fanfics,
        'videos': videos,
        'settings': settings_obj # <-- Передаем настройки в шаблон
    })

def fanfic_detail(request, pk):
    # pk - это уникальный номер (id) фанфика
    fanfic = get_object_or_404(Fanfic, pk=pk)
    return render(request, 'fanfic_detail.html', {'fanfic': fanfic})