# ML gRPC Service — Health & Predict API

Минимальный ML-сервис на основе **gRPC**, упакованный в **Docker**, реализующий два эндпоинта:

- `/health` — проверка состояния сервиса и версии модели  
- `/predict` — получение предсказания и confidence от ML-модели  

Проект выполнен в рамках **Модуля 2: Архитектурные паттерны для обслуживания ML-моделей**.

---

## Структура проекта

ml_grpc_service/
├── protos/
│ └── model.proto
├── server/
│ └── server.py
├── client/
│ └── client.py
├── models/
│ └── model.pkl
├── requirements.txt
├── Dockerfile
└── README.md


---

## Переменные окружения

В контейнере используются:

MODEL_PATH=/app/models/model.pkl
MODEL_VERSION=v1.0.0
PORT=50051


---

## Сборка и запуск контейнера

Из корня проекта:

```bash
docker build -t grpc-ml-service .
docker run -p 50051:50051 grpc-ml-service


После этого сервис доступен на порту 50051.

Проверка эндпоинтов
1. Проверка /health через grpcurl

grpcurl -plaintext -import-path protos -proto model.proto \
localhost:50051 mlservice.v1.PredictionService.Health

Ожидаемый ответ:

{
  "status": "ok",
  "modelVersion": "v1.0.0"
}


2. Проверка /predict через Python-клиент

В новом терминале:

python -m client.client


Пример ответа:

{
  "prediction": "1",
  "confidence": 0.92,
  "modelVersion": "v1.0.0"
}


Контракт gRPC

Контракт описан в файле:

protos/model.proto


Методы:

Health

Predict

Сгенерированные файлы:

model_pb2.py

model_pb2_grpc.py

Используемый стек

Python 3.11

gRPC / Protocol Buffers

scikit-learn

Docker

joblib

![alt text](image.png)

![alt text](image-1.png)

![alt text](image-2.png)

![alt text](image-3.png)