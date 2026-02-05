from django.db import models

# 1. Настройки заголовков (сохраняем)
class SiteSettings(models.Model):
    art_section_title = models.CharField("Заголовок раздела Артов", max_length=100, default="Визуальные проекты")
    fic_section_title = models.CharField("Заголовок раздела Текстов", max_length=100, default="Литература и Сценарии")
    video_section_title = models.CharField("Заголовок раздела Видео", max_length=100, default="Видео-проекты")

    def __str__(self):
        return "Настройки заголовков (Редактируй меня)"

    class Meta:
        verbose_name = "Настройка сайта"
        verbose_name_plural = "Настройки сайта"

# 2. Модель для артов
class ArtProject(models.Model):
    CATEGORY_CHOICES = [
        ('ai_photo', 'AI Фотосессии'),
        ('ai_art', 'AI Арт'),
        ('design', 'Дизайн для бизнеса (Маркетплейсы/Афиши)'),
    ]

    title = models.CharField("Название", max_length=100)
    category = models.CharField("Категория", max_length=20, choices=CATEGORY_CHOICES, default='ai_art')
    image = models.ImageField("Картинка", upload_to='arts/')
    description = models.TextField("Описание/Промт", blank=True)
    
    # НОВОЕ ПОЛЕ:
    order = models.IntegerField("Порядок отображения (1 - первый)", default=0)
    
    created_at = models.DateTimeField("Дата создания", auto_now_add=True)

    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name = "Арт/Проект"
        verbose_name_plural = "Визуальные проекты"
        # Сортировка: сначала по порядку (order), потом новые (created_at)
        ordering = ['order', '-created_at']

# 3. Модель для фанфиков
class Fanfic(models.Model):
    title = models.CharField("Название фанфика", max_length=200)
    cover = models.ImageField("Обложка", upload_to='covers/', blank=True)
    genre = models.CharField("Жанр/Пейринг", max_length=100)
    text = models.TextField("Текст произведения")
    status = models.CharField("Статус", max_length=50, choices=[('process', 'В процессе'), ('done', 'Завершен')], default='process')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Фанфик"
        verbose_name_plural = "Фанфики"

# 4. Модель для видео (ОБНОВЛЕННАЯ)
class Video(models.Model):
    title = models.CharField("Название видео", max_length=200)
    video_url = models.URLField("Ссылка на видео (YouTube/VK)")
    # Вот это новое поле:
    cover = models.ImageField("Обложка видео", upload_to='video_covers/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Видео"
        verbose_name_plural = "Видео"