import pika

HOST = 'localhost'
PORT = 5672
USER = 'guest'
PASSWORD = 'guest'

QUEUE = 'deliveries'

EXCHANGE_COMPLAINT = 'complaints'
QUEUE_COMPLAINT = 'complaints'

QUEUE_ORDERS = 'orders'

def new_connecton():
    return pika.BlockingConnection(
        pika.ConnectionParameters(HOST, PORT, credentials = pika.PlainCredentials(USER, PASSWORD)))

def connect():
    conn = new_connecton()
    channel = conn.channel()
    channel.exchange_declare(exchange=EXCHANGE_COMPLAINT, exchange_type='fanout', durable=True)
    channel.queue_declare(queue=QUEUE_COMPLAINT, durable=True)
    channel.queue_bind(queue=QUEUE_COMPLAINT, exchange=EXCHANGE_COMPLAINT)
    channel.queue_declare(queue=QUEUE, durable=True,
                          arguments={'x-dead-letter-exchange': EXCHANGE_COMPLAINT})
    channel.queue_declare(queue = QUEUE_ORDERS, durable=True)
    return conn, channel