from django.test import TestCase
from rest_framework.test import APIClient

class MessageStreamsTestCase(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.client.post('/api/util/msgs/32074986/10')
        self.client.post('/api/util/msgs/60701190/23')

    def test_limit_simultaneous_streams_by_ispb(self):
        for _ in range(6):
            response = self.client.get(
                '/api/pix/32074986/stream/start',
                headers={'accept': 'application/json'}
            )
            self.assertEqual(response.status_code, 200, 'stream opened')

        response = self.client.get(
            '/api/pix/32074986/stream/start',
            headers={'accept': 'application/json'}
        )
        self.assertEqual(response.status_code, 429, 'too many requests')

    def test_simultaneous_streams_interactions(self):
        stream_1 = self.client.get(
            '/api/pix/60701190/stream/start',
            headers={'accept': 'multipart/json'}
        )

        stream_2 = self.client.get(
            '/api/pix/60701190/stream/start',
            headers={'accept': 'multipart/json'}
        )

        self.assertEqual(stream_1.status_code, 200)
        self.assertEqual(stream_2.status_code, 200)

        self.assertEqual(len(stream_1.data), 10)
        self.assertEqual(len(stream_2.data), 10)

        interaction_1 = self.client.get(
            stream_1.headers['pull-next'],
            headers={'accept': 'multipart/json'}
        )

        self.assertEqual(interaction_1.status_code, 200)
        self.assertEqual(len(interaction_1.data), 3)

        interaction_2 = self.client.get(
            stream_2.headers['pull-next'],
            headers={'accept': 'multipart/json'}
        )

        self.assertEqual(interaction_2.status_code, 204)
