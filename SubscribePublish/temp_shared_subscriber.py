import sys
import pika

name = sys.argv[1] if len(sys.argv) > 1 else 'subscriber'

conn = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = conn.channel()
channel.exchange_declare(exchange='announcements', exchange_type='fanout', durable=True)
queue_name = "Temporary group"
channel.queue_declare(queue=queue_name, durable=True, auto_delete=True) #bukvalno jedina razlika u odnosu na temp_subscriber
channel.queue_bind(queue=queue_name, exchange='announcements')
print('My queue:', queue_name)

def on_message(ch, method, properties, body):
    print(name, 'received:', body.decode())

channel.basic_consume(queue=queue_name, on_message_callback=on_message, auto_ack=True)
print('Waiting for messages... (Ctrl+C to exit)')
try:
    channel.start_consuming()
except KeyboardInterrupt:
    conn.close()