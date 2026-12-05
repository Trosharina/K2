from pydantic import ValidationError

from messages import Delivery
from rabbitmq import QUEUE_COMPLAINT, connect

conn, channel = connect()

def on_message(ch, method, properties, body):
    try:
        delivery = Delivery.model_validate_json(body)
        print(f"Complaint: {delivery.article} x {delivery.amount} (damaged = {delivery.damaged})")
    except ValidationError:
        print(f"Invalid message complaint: {body.decode()}")
    ch.basic_ack(method.delivery_tag)

channel.basic_consume(queue=QUEUE_COMPLAINT, on_message_callback=on_message)
print("Waiting for complaints ... (CTRL + C to exit)")

try:
    channel.start_consuming()
except KeyboardInterrupt:
    conn.close()