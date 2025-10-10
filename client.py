import grpc
import chat_pb2
import chat_pb2_grpc
import time


def run():
    channel = grpc.insecure_channel('localhost:50051')
    stub = chat_pb2_grpc.ChatServiceStub(channel)

    # Простой запрос-ответ
    print("--- Простой запрос ---")
    response = stub.SendMessage(chat_pb2.MessageRequest(
        text="Привет!",
        sender="Клиент"
    ))
    print(f"Ответ: \"{response.text}\" (от {response.sender} в {response.timestamp})")

    # Потоковая передача
    print("\n--- Потоковый чат ---")

    def generate_messages():
        messages = ["Как дела?", "Что нового?", "Пока!"]
        for msg in messages:
            yield chat_pb2.MessageRequest(text=msg, sender="Клиент")
            time.sleep(1)

    responses = stub.ChatStream(generate_messages())
    for response in responses:
        print(f"Потоковый ответ: {response.text} (в {response.timestamp})")


if __name__ == '__main__':
    run()