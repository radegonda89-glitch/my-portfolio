from django.contrib import admin
from .models import ArtProject, Fanfic, Video, SiteSettings

# Настройка для Артов (чтобы менять порядок в списке)
class ArtProjectAdmin(admin.ModelAdmin):
    # Показываем эти колонки
    list_display = ('title', 'category', 'order', 'created_at')
    # Разрешаем редактировать 'order' (порядок) прямо в списке
    list_editable = ('order',)
    # Добавляем фильтр справа
    list_filter = ('category',)

# Регистрируем модели
admin.site.register(ArtProject, ArtProjectAdmin)
admin.site.register(Fanfic)
admin.site.register(Video)
admin.site.register(SiteSettings)