from celery import shared_task
from django.contrib.contenttypes.models import ContentType
from django.db.models import F

@shared_task
def increment_content_counters(content_ids):
    for content_type_id, object_id in content_ids:
        content_type = ContentType.objects.get(id=content_type_id)
        model_class = content_type.model_class()
        model_class.objects.filter(id=object_id).update(counter=F('counter') + 1)