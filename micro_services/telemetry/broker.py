from faststream import FastStream
from faststream.confluent import KafkaBroker

from src.schemas import TelemetryDataKafkaSchema

broker = KafkaBroker('localhost:9092')
kafka_app = FastStream(broker)


@broker.subscriber('in-topic')
async def handle_msg(data: TelemetryDataKafkaSchema) -> None:
    return
