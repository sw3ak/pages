from rest_framework import generics
from rest_framework.response import Response
from .models import Page
from .serializers import PageListSerializer, PageDetailSerializer
from .tasks import increment_content_counters

class PageListView(generics.ListAPIView):
    queryset = Page.objects.all()
    serializer_class = PageListSerializer

class PageDetailView(generics.RetrieveAPIView):
    queryset = Page.objects.all()
    serializer_class = PageDetailSerializer

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        content_ids = []
        for pc in instance.contents.all():
            content_ids.append((pc.content_type_id, pc.object_id))
        increment_content_counters(content_ids)
        instance.refresh_from_db()
        serializer = self.get_serializer(instance)
        data = serializer.data
        return Response(data)