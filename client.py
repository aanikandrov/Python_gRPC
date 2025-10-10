import grpc
import chat_pb2
import chat_pb2_grpc
import time


def client_run():
    channel = grpc.insecure_channel('localhost:50051')
    stub = chat_pb2_grpc.ChatServiceStub(channel)

    # Простой запрос-ответ
    print("--- Простой запрос ---")

    request = chat_pb2.MessageRequest(
        text="Привет!",
        sender="client"
    )
    response = stub.SendMessage(request)

    print(f"Ответ: \"{response.text}\" (от {response.sender} в {response.timestamp})")

    # Потоковая передача
    print("\n--- Потоковый чат ---")

    def generate_messages():
        messages = ["Как дела", "Что нового", "Скинь лабу по ТСиОСМ", "Пока"]
        for msg in messages:
            yield chat_pb2.MessageRequest(text=msg, sender="client")
            time.sleep(1)

    responses = stub.ChatStream(generate_messages())

    for response in responses:
        print(f"Потоковый ответ: {response.text} (от {response.sender} в {response.timestamp})")


if __name__ == '__main__':
    client_run()