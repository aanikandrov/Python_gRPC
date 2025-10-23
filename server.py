import grpc
from concurrent import futures
import time
from datetime import datetime
# import proto
from proto import chat_pb2, chat_pb2_grpc

class ChatServicer(chat_pb2_grpc.ChatServiceServicer):

    # тут запрос
    def SendMessage(self, request, context):

        # Получил сообщение от клиента
        print(f"Получен единичный запрос \"{request.text}\" (от {request.sender}): ")

        # Отвечает обратно
        response = chat_pb2.MessageResponse(
            text=f"{request.text[::-1]}",  # сообщение в обратном порядке
            sender="server",
            timestamp=datetime.now().strftime("%H:%M:%S")
        )
        print(f"Отправил ответ: \"{response.text}\"")

        # Возвращает ответ
        return response

    # тут итератор (много запросов)
    def ChatStream(self, request_iterator, context):
        for request in request_iterator:
            current_time = datetime.now().strftime("%H:%M:%S")
            print(f"Пришёл потоковый запрос \"{request.text}\" (от {request.sender} в {current_time})")

            response = chat_pb2.MessageResponse(
                text=f"{request.text[::-1]}", # сообщение в обратном порядке
                sender="server",
                timestamp=datetime.now().strftime("%H:%M:%S")
            )
            print(f"Ответил: \"{response.text}\"")

            # yield - ключевое слово для создания генераторов
                # return - останавливает функцию
                # yield - ставит на паузу, возвращает значение, сохраняет состояние функции
                    # чтобы продолжить с того места где остановились в следующий вызов
            time.sleep(4)
            yield response


def server_run():
    # print()

    # 10 потоков для обработки запросов
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    chat_pb2_grpc.add_ChatServiceServicer_to_server(ChatServicer(), server)
    # слушаем порт
    server.add_insecure_port('0.0.0.0:50051')
    # в фоновом режиме
    server.start()
    print("Сервер запущен на порту 50051...")

    try:
        while True:
            time.sleep(86400)
    except KeyboardInterrupt:
        server.stop(0)


if __name__ == '__main__':
    server_run()