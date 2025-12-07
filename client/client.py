import grpc
import model_pb2
import model_pb2_grpc


def run():
    channel = grpc.insecure_channel("localhost:50051")
    stub = model_pb2_grpc.PredictionServiceStub(channel)

    # Health
    health_response = stub.Health(model_pb2.HealthRequest())
    print("Health response:")
    print(health_response)

    # Predict (пример из Iris)
    features = [5.1, 3.5, 1.4, 0.2]

    predict_response = stub.Predict(
        model_pb2.PredictRequest(features=features)
    )
    print("\nPredict response:")
    print(predict_response)


if __name__ == "__main__":
    run()
