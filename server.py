from urllib import response

import grpc
from concurrent import futures
import time
import chat_pb2
import chat_pb2_grpc
from datetime import datetime


class ChatServicer(chat_pb2_grpc.ChatServiceServicer):

    def SendMessage(self, request, context):

        # Получил сообщение от клиента
        print(f"Получен единичный запрос \"{request.text}\" (от {request.sender}): ")

        # Отвечает обратно
        response = chat_pb2.MessageResponse(
            text=f"{request.text[::-1]}",  # сообщение в обратном порядке
            sender="server",
            timestamp=datetime.now().strftime("%H:%M:%S")
        )
        print(f"Ответил: \"{response.text}\"\n")

        # Возвращает ответ
        return response


    def ChatStream(self, request_iterator, context):
        for request in request_iterator:
            print(f"Пришёл потоковый запрос \"{request.text}\" (от {request.sender} в {datetime.now().strftime("%H:%M:%S")})")

            response = chat_pb2.MessageResponse(
                text=f"{request.text[::-1]}", # сообщение в обратном порядке
                sender="server",
                timestamp=datetime.now().strftime("%H:%M:%S")
            )
            print(f"Ответил: \"{response.text}\"\n")

            # yield - ключевое слово для создания генераторов
                # return - останавливает функцию
                # yield - ставит на паузу, возвращает значение, сохраняет состояние функции
                    # чтобы продолжить с того места где остановились в следующий вызов
            yield response


def server_run():
    print()

    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    chat_pb2_grpc.add_ChatServiceServicer_to_server(ChatServicer(), server)
    server.add_insecure_port('[::]:50051')
    server.start()
    print("Сервер запущен на порту 50051...\n")

    try:
        while True:
            time.sleep(86400)
    except KeyboardInterrupt:
        server.stop(0)


if __name__ == '__main__':
    server_run()