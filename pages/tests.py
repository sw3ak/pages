from django.test import TestCase
from rest_framework.test import APIClient
from django.contrib.contenttypes.models import ContentType
from django.urls import reverse
from pages.models import Page, Video, Audio, PageContent


class PageAPITestCase(TestCase):
    def setUp(self):
        self.client = APIClient()

        self.page1 = Page.objects.create(title="Тестовая страница 1")
        self.page2 = Page.objects.create(title="Тестовая страница 2")

        self.video = Video.objects.create(
            title="Тестовое видео",
            video_url="http://google.com",
            subtitles_url="http://google.com",
            counter=0
        )
        self.audio = Audio.objects.create(
            title="Тестовое аудио",
            text="Текст",
            counter=0
        )

        PageContent.objects.create(
            page=self.page1,
            content_type=ContentType.objects.get_for_model(Video),
            object_id=self.video.id,
            order=1
        )
        PageContent.objects.create(
            page=self.page1,
            content_type=ContentType.objects.get_for_model(Audio),
            object_id=self.audio.id,
            order=2
        )

    def test_page_list_api(self):
        response = self.client.get(reverse('page-list'))

        self.assertEqual(response.status_code, 200)

        self.assertEqual(response.data['count'], 2)
        self.assertEqual(len(response.data['results']), 2)
        self.assertIsNone(response.data['next'])
        self.assertIsNone(response.data['previous'])

        page_data = response.data['results'][0]
        self.assertEqual(page_data['id'], self.page1.id)
        self.assertEqual(page_data['title'], "Тестовая страница 1")
        self.assertEqual(page_data['detail_url'], f"http://testserver/api/pages/{self.page1.id}/")

        page_data = response.data['results'][1]
        self.assertEqual(page_data['id'], self.page2.id)
        self.assertEqual(page_data['title'], "Тестовая страница 2")
        self.assertEqual(page_data['detail_url'], f"http://testserver/api/pages/{self.page2.id}/")

    def test_page_detail_api(self):
        response = self.client.get(reverse('page-detail', kwargs={'pk': self.page1.id}))

        self.assertEqual(response.status_code, 200)

        self.assertEqual(response.data['id'], self.page1.id)
        self.assertEqual(response.data['title'], "Тестовая страница 1")

        contents = response.data['contents']
        self.assertEqual(len(contents), 2)

        video_data = contents[0]
        self.assertEqual(video_data['id'], self.video.id)
        self.assertEqual(video_data['title'], "Тестовое видео")
        self.assertEqual(video_data['type'], "video")
        self.assertEqual(video_data['video_url'], "http://google.com")
        self.assertEqual(video_data['subtitles_url'], "http://google.com")
        self.assertEqual(video_data['counter'], 1)

        audio_data = contents[1]
        self.assertEqual(audio_data['id'], self.audio.id)
        self.assertEqual(audio_data['title'], "Тестовое аудио")
        self.assertEqual(audio_data['type'], "audio")
        self.assertEqual(audio_data['text'], "Текст")
        self.assertEqual(audio_data['counter'], 1)

        self.video.refresh_from_db()
        self.audio.refresh_from_db()
        self.assertEqual(self.video.counter, 1)
        self.assertEqual(self.audio.counter, 1)