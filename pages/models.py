from django.db import models
from django.contrib.contenttypes.fields import GenericForeignKey
from django.contrib.contenttypes.models import ContentType

class Content(models.Model):
    title = models.CharField(max_length=255, verbose_name="Заголовок")
    counter = models.PositiveIntegerField(default=0, verbose_name="Счетчик просмотров")

    class Meta:
        abstract = True

    def __str__(self):
        return self.title

class Video(Content):
    video_url = models.URLField(verbose_name="Ссылка на видеофайл")
    subtitles_url = models.URLField(blank=True, null=True, verbose_name="Ссылка на файл субтитров")

class Audio(Content):
    text = models.TextField(verbose_name="Текст")

class Page(models.Model):
    title = models.CharField(max_length=255, verbose_name="Заголовок")

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['id']

class PageContent(models.Model):
    page = models.ForeignKey(Page, on_delete=models.CASCADE, related_name='contents')
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE)
    object_id = models.PositiveIntegerField()
    content_object = GenericForeignKey('content_type', 'object_id')
    order = models.PositiveIntegerField(default=0, verbose_name="Порядок")

    class Meta:
        ordering = ['order']
        unique_together = ['page', 'order']

    def __str__(self):
        return f"{self.page.title} - {self.content_object.title} (order: {self.order})"