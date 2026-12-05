import random
import sys
import uuid

import pika
from pydantic import ValidationError

from messages import *
from rabbitmq import QUEUE, QUEUE_ORDERS, connect

name = sys.argv[1] if len(sys.argv) > 1 else "Seller"

RESPONSE_DEADLINE = 5

state = {article: 0 for article in Article}

conn, channel = connect()

reply_queue = channel.queue_declare(queue='', exclusive=True).method.queue

def output(message):
    print(f"[{name}] {message} | state: " + ', '.join(f"{a} = {k}" for a, k in state.items()))

def on_message(ch, method, properties, body):
    try:
        delivery = Delivery.model_validate_json(body)
    except ValidationError:
        output(f"Invalid delivery discarded: {body.decode()}")
        ch.basic_nack(method.delivery_tag, requeue = False)
        return
    if delivery.damaged:
        output(f"Damaged delivery coplaint: {delivery.article} x {delivery.amount}")
        ch.basic_nack(method.delivery_tag, requeue = False)
        return
    state[delivery.article] += delivery.amount
    output(f"Delivery received: {delivery.article} x {delivery.amount}")
    ch.basic_ack(method.delivery_tag)

def immediate_order(article):
    output(f"Out of articles: {article} - requesting immediate order")
    mark = str(uuid.uuid4())
    channel.basic_publish(
        exchange='', routing_key=QUEUE_ORDERS,
        body = Order(prodavac = name, article = article).model_dump_json(),
        properties=pika.BasicProperties(
            content_type='application/json',
            reply_to=reply_queue,
            correlation_id=mark,
            expiration=str(RESPONSE_DEADLINE * 1000)
        )
    )
    for method, properties, body in channel.basic_consume(queue = reply_queue, auto_ack=True,
                                                          inactivity_timeout = RESPONSE_DEADLINE):
        if method is None:
            output("Supplier is not responding to immediate orders")
            break
        if properties.correlation_id != mark:
            continue
        try:
            response = OrderResponse.model_validate_json(body)
        except ValidationError:
            output(f"Invalid response for immediate order: {body.decode()}")
            break
        if response.delivery is None:
            output(f"Supplier declined immediate order for {article}")
        else:
            state[response.delivery.article] += response.delivery.amount
            output(f"Immediate order received: {response.delivery.article} x {response.delivery.amount}")
        break
    channel.cancel()

def sell():
    article = random.choice(list(Article))
    if state[article] > 0:
        state[article] -= 1
        output(f"Sold item: {article}")
        if state[article] == 0:
            immediate_order(article)
    else:
        output(f"Buyer requests {article}, out of stock")
    schedule_sale()

def schedule_sale():
    conn.call_later(random.uniform(4, 8), sell)

channel.basic_consume(queue=QUEUE, on_message_callback=on_message)
schedule_sale()
print(f"{name} working... (CTRL + C to exit)")

try:
    channel.start_consuming()
except KeyboardInterrupt:
    conn.close()