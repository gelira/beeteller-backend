from django.db import transaction
from django.db.utils import ProgrammingError
from django.shortcuts import get_object_or_404
from rest_framework.views import APIView
from rest_framework.response import Response

from core.models import MessageStream, InteractionStream
from core.serializers import PixMessageSerializer
from core.services import (
    create_transactions_randomly,
    create_interaction_stream,
    fetch_pix_messages_for_stream,
    create_pull_next_uri
)

def generate_pix_message_stream_response(interaction, multipart):
    next_interaction = create_interaction_stream(
        interaction.ispb,
        interaction.messageStream,
        True
    )

    qs = fetch_pix_messages_for_stream(interaction.ispb, multipart)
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

class StartStreamView(APIView):
    def get(self, request, ispb=None):
        multipart = request.headers['accept'] == 'multipart/json'

        try:
            with transaction.atomic():
                stream = MessageStream.objects.create(ispb=ispb)
                interaction = create_interaction_stream(ispb, stream)

                return generate_pix_message_stream_response(interaction, multipart)

        except ProgrammingError:
            return Response(status=429)

class InteractionStreamView(APIView):
    def get(self, request, ispb=None, interaction_id=None):
        multipart = request.headers['accept'] == 'multipart/json'

        interaction = get_object_or_404(
            InteractionStream.objects.prefetch_related('messageStream'),
            ispb=ispb,
            interactionId=interaction_id
        )

        with transaction.atomic():
            return generate_pix_message_stream_response(interaction, multipart)

class UtilView(APIView):
    def post(self, _, ispb=None, quantity=None):
        create_transactions_randomly(ispb, quantity)

        return Response(status=204)
