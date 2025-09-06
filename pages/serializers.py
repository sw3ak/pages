from rest_framework import serializers
from .models import Page

class ContentSerializer(serializers.Serializer):
    id = serializers.IntegerField(source='content_object.id')
    title = serializers.CharField(source='content_object.title')
    counter = serializers.IntegerField(source='content_object.counter')
    type = serializers.CharField(source='content_type.model')

    video_url = serializers.URLField(source='content_object.video_url', required=False)
    subtitles_url = serializers.URLField(source='content_object.subtitles_url', required=False)
    text = serializers.CharField(source='content_object.text', required=False)


class PageListSerializer(serializers.ModelSerializer):
    detail_url = serializers.HyperlinkedIdentityField(view_name='page-detail', lookup_field='pk')

    class Meta:
        model = Page
        fields = ['id', 'title', 'detail_url']

class PageDetailSerializer(serializers.ModelSerializer):
    contents = serializers.SerializerMethodField()

    def get_contents(self, obj):
        page_contents = obj.contents.all()
        return ContentSerializer(page_contents, many=True).data

    class Meta:
        model = Page
        fields = ['id', 'title', 'contents']