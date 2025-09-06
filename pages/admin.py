from django.contrib import admin
from .models import Page, PageContent, Video, Audio

class PageContentInline(admin.TabularInline):
    model = PageContent
    extra = 1
    fields = ('content_type', 'object_id', 'order')

@admin.register(Page)
class PageAdmin(admin.ModelAdmin):
    list_display = ('title',)
    search_fields = ('^title',)
    inlines = [PageContentInline]

@admin.register(Video)
class VideoAdmin(admin.ModelAdmin):
    list_display = ('title', 'counter')
    search_fields = ('^title',)

@admin.register(Audio)
class AudioAdmin(admin.ModelAdmin):
    list_display = ('title', 'counter')
    search_fields = ('^title',)
