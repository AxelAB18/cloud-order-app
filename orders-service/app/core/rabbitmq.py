import pika
import json

RABBITMQ_HOST = "rabbitmq"
QUEUE_NAME = "order_created"

def publish_order_created(order):
    connection = pika.BlockingConnection(
        pika.ConnectionParameters(host=RABBITMQ_HOST)
    )
    channel = connection.channel()

    channel.queue_declare(queue=QUEUE_NAME, durable=True)

    message = {
        "order_id": order.id,
        "user_email": order.user_email,
        "total": order.total
    }

    channel.basic_publish(
        exchange="",
        routing_key=QUEUE_NAME,
        body=json.dumps(message)
    )

    connection.close()
