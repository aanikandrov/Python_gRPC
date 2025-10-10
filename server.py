import grpc
from concurrent import futures
import time
import chat_pb2
import chat_pb2_grpc
from datetime import datetime


class ChatServicer(chat_pb2_grpc.ChatServiceServicer):
    def SendMessage(self, request, context):
        print(f"Получено сообщение от {request.sender}: {request.text}")
        response = chat_pb2.MessageResponse(
            text=f"Ответ на: '{request.text}'",
            sender="Сервер",
            timestamp=datetime.now().strftime("%H:%M:%S")
        )
        return response

    def ChatStream(self, request_iterator, context):
        for request in request_iterator:
            print(f"Потоковое сообщение от {request.sender}: {request.text}")
            response = chat_pb2.MessageResponse(
                text=f"Эхо: {request.text}",
                sender="Сервер",
                timestamp=datetime.now().strftime("%H:%M:%S")
            )
            yield response


def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    chat_pb2_grpc.add_ChatServiceServicer_to_server(ChatServicer(), server)
    server.add_insecure_port('[::]:50051')
    server.start()
    print("Сервер запущен на порту 50051...")

    try:
        while True:
            time.sleep(86400)
    except KeyboardInterrupt:
        server.stop(0)


if __name__ == '__main__':
    serve()