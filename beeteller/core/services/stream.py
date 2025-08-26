from core.models import InteractionStream, PixMessage
from core.utils import generate_random_str

def create_interaction_stream(ispb, message_stream):
    return InteractionStream.objects.create(
        ispb=ispb,
        messageStream=message_stream,
        interactionId=generate_random_str(12, False)
    )

def fetch_pix_messages_for_stream(ispb, multipart):
    qs = PixMessage.objects.select_for_update(skip_locked=True)\
        .filter(recebedorIspb=ispb, interactionStream=None)
    
    if multipart:
        return qs[:10]
    
    return qs[:1]

def create_interaction_uri(interaction):
    return f'/api/pix/{interaction.ispb}/stream/{interaction.interactionId}'
