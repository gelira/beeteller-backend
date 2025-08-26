from django.db import transaction
from django.db.utils import ProgrammingError
from rest_framework.views import APIView
from rest_framework.response import Response

from core.models import MessageStream
from core.serializers import PixMessageSerializer
from core.services import (
    create_transactions_randomly,
    create_interaction_stream,
    fetch_pix_messages_for_stream,
    create_pull_next_uri
)

class StartStreamView(APIView):
    def get(self, request, ispb=None):
        multipart = request.headers['accept'] == 'multipart/json'

        try:
            with transaction.atomic():
                stream = MessageStream.objects.create(ispb=ispb)
                
                interaction = create_interaction_stream(ispb, stream)
                next_interaction = create_interaction_stream(ispb, stream, True)

                qs = fetch_pix_messages_for_stream(ispb, multipart)
                empty = qs.count() <= 0

                headers = {
                    'Pull-Next': create_pull_next_uri(next_interaction)
                }

                if empty:
                    return Response(status=204, headers=headers)

                for message in qs:
                    message.interactionStream = interaction
                    message.save()

                if multipart:
                    ser = PixMessageSerializer(qs, many=True)

                else:
                    ser = PixMessageSerializer(qs[0])
                
                return Response(status=200, headers=headers, data=ser.data)

        except ProgrammingError:
            return Response(status=429)

class UtilView(APIView):
    def post(self, _, ispb=None, quantity=None):
        create_transactions_randomly(ispb, quantity)

        return Response(status=204)
