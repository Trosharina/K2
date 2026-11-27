import sys
import time
import pika

name = sys.argv[1] if len(sys.argv) > 1 else 'primalac'

conn = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = conn.channel()
channel.queue_declare(queue="works", durable=True)
channel.basic_qos(prefetch_count=1)

def on_message(ch, method, properties, body):
    print(name, "starts: ", body.decode())
    time.sleep(5)
    print(name, "finished: ", body.decode())
    ch.basic_ack(method.delivery_tag)

channel.basic_consume(queue='works', on_message_callback=on_message)
print("Waiting for messages (Ctrl + C for exit)")
try:
    channel.start_consuming()
except KeyboardInterrupt:
    conn.close()