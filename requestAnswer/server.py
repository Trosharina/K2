import pika

conn = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = conn.channel()
channel.queue_declare(queue='requests', durable=True)

def on_message(ch, method, properties, body):
    a, b = body.decode().split('+')
    print("Calculating", body.decode())
    ch.basic_publish(exchange='', routing_key=properties.reply_to, body=str(int(a) + int(b)),
                         properties=pika.BasicProperties(correlation_id=properties.correlation_id))
    ch.basic_ack(method.delivery_tag)

channel.basic_consume(queue='requests', on_message_callback=on_message)
print("Server waiting for responses (CTRL+C to exit)")
try:
    channel.start_consuming()
except KeyboardInterrupt:
    conn.close()