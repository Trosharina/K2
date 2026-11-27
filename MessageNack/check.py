import pika

conn = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = conn.channel()

channel.exchange_declare(exchange='declined', exchange_type='fanout', durable=True)
channel.queue_declare(queue = 'declined', durable=True)
channel.queue_bind(queue='declined', exchange='declined')

channel.queue_declare(queue='orders', durable=True, arguments={'x-dead-letter-exchange': 'declined'})

def on_message(ch, method, properties, body):
    try:
        quantity = int(body)
        print("Working: ", quantity, " amount")
        ch.basic_ack(method.delivery_tag)
    except ValueError:
        print("Invalid Order: ", body.decode())
        ch.basic_nack(method.delivery_tag, requeue = False)

channel.basic_consume(queue='orders', on_message_callback=on_message)
print("Waiting on orders (CTRL + C to exit)")
try:
    channel.start_consuming()
except KeyboardInterrupt:
    conn.close()