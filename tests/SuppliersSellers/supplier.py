import random

import pika
from pydantic import ValidationError

from messages import Article, OrderResponse, Delivery, Order
from rabbitmq import QUEUE, QUEUE_ORDERS, connect

IMMEDIATE_AMOUNT = 5
DAMAGED_RATE = 0.1
ACCEPTENCE_RATE = 0.7

conn, channel = connect()
channel.confirm_delivery()

def on_order(ch, method, properties, body):
    try:
        order = Order.model_validate_json()
    except ValidationError:
        print(f"Invalid order discarded: {body.decode()}")
        ch.basic_nack(method.delivery_tag, requeue = False)
        return

    if random.random() < ACCEPTENCE_RATE:
        response = OrderResponse(
            delivery = Delivery(article=order.article, amount = IMMEDIATE_AMOUNT)
        )
        print(f"Immediate order by {order.seller}: {order.article} - accepted")
    else:
        response = OrderResponse()
        print(f"Immediate order by {order.seller}: {order.article} - declined")

    ch.basic_publish(
        exchange='', routing_key = properties.reply_to,
        body = response.model_dump_json(),
        properties = pika.BasicProperties(content_type='application/json',
                                          correlation_id=properties.correlation_id)
    )
    ch.basic_ack(method.delivery_tag)

channel.basic_consume(queue=QUEUE_ORDERS, on_message_callback=on_order)

try:
    while True:
        delivery = Delivery(
            article=random.choice(list(Article)),
            amount = random.randint(5, 15),
            damaged=random.random() < DAMAGED_RATE
        )
        mark = "(DAMAGED)" if delivery.damaged else ""
        try:
            channel.basic_publish(
                exchange='', routing_key=QUEUE,
                body = delivery.model_dump_json(),
                properties=pika.BasicProperties(content_type='application/json', delivery_mode=2),
                mandatory=True
            )
            print(f"Delivery sent: {delivery.article} x {delivery.amount}{mark} - server confirmed")
        except pika.exceptions.UnroutableError:
            print(f"Delivery: {delivery.article} x {delivery.amount} did not get into a single queue !")

        conn.sleep(random.uniform(15 ,30))
except KeyboardInterrupt:
    conn.close()