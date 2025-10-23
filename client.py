import grpc
from proto import chat_pb2, chat_pb2_grpc
import time


def client_run():
    # print()
    channel = grpc.insecure_channel('server:50051')
    stub = chat_pb2_grpc.ChatServiceStub(channel)

    # Простой запрос-ответ
    message_text = "Привет!"
    print(f"Отправил единичный запрос \"{message_text}\"")

    request = chat_pb2.MessageRequest(
        text=message_text,
        sender="client"
    )

    response = stub.SendMessage(request)
    print(f"Пришёл ответ: \"{response.text}\" (от {response.sender} в {response.timestamp})")
    time.sleep(4)




    # Потоковая передача
    def generate_messages():
        messages = ["Как дела", "Что нового", "Скинь лабу по ТСиОСМ", "Пока"]

        for msg in messages:
            print(f"Отправил потоковый запрос \"{msg}\"")
            yield chat_pb2.MessageRequest(text=msg, sender="client")
            time.sleep(4)

    responses = stub.ChatStream(generate_messages())

    for response in responses:
        print(f"Пришёл ответ: {response.text} (от {response.sender} в {response.timestamp})")


if __name__ == '__main__':
    client_run()