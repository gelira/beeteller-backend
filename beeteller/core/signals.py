from django.dispatch import receiver
from django.db.models.signals import post_save

from core.models import PixMessage

@receiver(post_save, sender=PixMessage)
def publish_new_pix_message_event(sender, instance, created, **kwargs):
    print('sender', sender)
    print('instance', instance)
    print('created', created)
