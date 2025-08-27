import os
from redis import Redis

REDIS_HOST = os.getenv('REDIS_HOST')

def get_redis_connection():
    return Redis(host=REDIS_HOST)

def publish_message_to_ispb_channel(ispb, message):
    con = get_redis_connection()

    con.publish(f'ispb:{ispb}', message)
    con.close()

def wait_message_from_ispb_channel(ispb, timeout=8):
    con = get_redis_connection()

    channel = f'ispb:{ispb}'

    subscription = con.pubsub()
    subscription.subscribe(channel)
    subscription.get_message(timeout=timeout) # Confirmation message

    message = subscription.get_message(timeout=timeout)

    subscription.unsubscribe(channel)
    subscription.close()

    return message
