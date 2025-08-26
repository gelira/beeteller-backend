from django.db import transaction
from django.db.utils import ProgrammingError
from rest_framework.views import APIView
from rest_framework.response import Response

from core.models import MessageStream, InteractionStream, PixMessage
from core.serializers import PixMessageSerializer
from core.services import create_transactions_randomly
from core.utils import generate_random_str

class StartStreamView(APIView):
    def get(self, request, ispb=None):
        multiple = request.headers['accept'] == 'multipart/json'

        try:
            with transaction.atomic():
                stream = MessageStream.objects.create(ispb=ispb)
                
                interaction = InteractionStream.objects.create(
                    ispb=ispb,
                    messageStream=stream,
                    interactionId=generate_random_str(12, False)
                )

                qs = PixMessage.objects.select_for_update(skip_locked=True)\
                    .filter(recebedorIspb=ispb, interactionStream=None)[:10]
                
                next_interaction = InteractionStream.objects.create(
                    ispb=ispb,
                    messageStream=stream,
                    interactionId=generate_random_str(12, False)
                )

                if multiple:
                    empty = qs.count() < 1
                    ser = PixMessageSerializer(qs, many=True)

                    for message in qs:
                        message.interactionStream = interaction
                        message.save()

                else:
                    message = qs.first()
                    empty = message is None
                    ser = PixMessageSerializer(message)

                    if message:
                        message.interactionStream = interaction
                        message.save()

                pull_next = f'/api/pix/{ispb}/stream/{next_interaction.interactionId}'

                if empty:
                    return Response(status=204, headers={'Pull-Next': pull_next})
                
                return Response(status=200, headers={'Pull-Next': pull_next}, data=ser.data)

        except ProgrammingError:
            return Response(status=429)

class UtilView(APIView):
    def post(self, _, ispb=None, quantity=None):
        create_transactions_randomly(ispb, quantity)

        return Response(status=204)
