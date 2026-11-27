import sys
import uuid
import pika

expresion = sys.argv[1]
conn = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = conn.channel()
channel.queue_declare(queue='requests', durable=True)
reply_queue = channel.queue_declare(queue='', exclusive=True).method.queue
symbol = str(uuid.uuid4())

channel.basic_publish(exchange='', routing_key='requests', body = expresion,
                      properties=pika.BasicProperties(reply_to=reply_queue, correlation_id=symbol))

for method, properties, body in channel.consume(queue=reply_queue, auto_ack=True, inactivity_timeout=5):
    if method is None:
        print('Invalid Server')
        break
    if properties.correlation_id == symbol:
        print(expresion, "=", body.decode())
        break
conn.close()