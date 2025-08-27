import time
from django.test import TestCase
from rest_framework.test import APIClient

class MessageStreamsTestCase(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.client.post('/api/util/msgs/32074986/10')
        self.client.post('/api/util/msgs/60701190/21')

    def test_limit_simultaneous_streams_by_ispb(self):
        for _ in range(6):
            # Os 6 primeiros streams vão ser iniciados normalmente
            response = self.client.get(
                '/api/pix/32074986/stream/start',
                headers={'accept': 'application/json'}
            )
            self.assertEqual(response.status_code, 200, 'stream opened')

        # O 7o stream n"ao será criado, retornando status 429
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

        # Dois streams simultaneos criados com sucesso
        self.assertEqual(stream_1.status_code, 200)
        self.assertEqual(stream_2.status_code, 200)

        # Retornos na forma de lista (Accept: multipart/json)
        self.assertIsInstance(stream_1.data, list)
        self.assertIsInstance(stream_2.data, list)

        # Quantidade máxima de mensagens listadas por interação (10 mensagens)
        self.assertEqual(len(stream_1.data), 10)
        self.assertEqual(len(stream_2.data), 10)

        e2e_ids_stream_1 = [x['endToEndId'] for x in stream_1.data]
        e2e_ids_stream_2 = [x['endToEndId'] for x in stream_2.data]

        # Transações de endToEndId diferentes entre cada interação
        for eid in e2e_ids_stream_1:
            self.assertNotIn(eid, e2e_ids_stream_2)

        tx_ids_stream_1 = [x['txId'] for x in stream_1.data]
        tx_ids_stream_2 = [x['txId'] for x in stream_2.data]

        # Transações de txId diferentes entre cada interação
        for tid in tx_ids_stream_1:
            self.assertNotIn(tid, tx_ids_stream_2)

        interaction_1 = self.client.get(
            stream_1.headers['pull-next'],
            headers={'accept': 'application/json'}
        )

        # Interação com retorno de apenas uma mensagem (Accept: application/json)
        self.assertEqual(interaction_1.status_code, 200)
        self.assertIsInstance(interaction_1.data, dict)

        start_time = time.perf_counter()

        interaction_2 = self.client.get(
            stream_2.headers['pull-next'],
            headers={'accept': 'application/json'}
        )

        end_time = time.perf_counter()

        # Interação com retorno vazio após 8 segundos
        self.assertGreaterEqual(end_time - start_time, 8)
        self.assertEqual(interaction_2.status_code, 204)
        self.assertIsNone(interaction_2.data)
