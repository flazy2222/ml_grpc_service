import grpc
from concurrent import futures
import os
import joblib
import numpy as np

import model_pb2
import model_pb2_grpc


MODEL_PATH = os.getenv("MODEL_PATH", "models/model.pkl")
MODEL_VERSION = os.getenv("MODEL_VERSION", "v1.0.0")


class PredictionService(model_pb2_grpc.PredictionServiceServicer):

    def __init__(self):
        self.model = joblib.load(MODEL_PATH)

    def Health(self, request, context):
        return model_pb2.HealthResponse(
            status="ok",
            modelVersion=MODEL_VERSION
        )

    def Predict(self, request, context):
        try:
            features = np.array(request.features).reshape(1, -1)
            probs = self.model.predict_proba(features)[0]

            prediction = str(np.argmax(probs))
            confidence = float(np.max(probs))

            return model_pb2.PredictResponse(
                prediction=prediction,
                confidence=confidence,
                modelVersion=MODEL_VERSION
            )

        except Exception as e:
            context.set_details(str(e))
            context.set_code(grpc.StatusCode.INTERNAL)
            return model_pb2.PredictResponse()


def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    model_pb2_grpc.add_PredictionServiceServicer_to_server(
        PredictionService(), server
    )

    port = os.getenv("PORT", "50051")
    server.add_insecure_port(f"[::]:{port}")
    server.start()
    print(f"gRPC server started on port {port}")
    print(f"Model path: {MODEL_PATH}")
    print(f"Model version: {MODEL_VERSION}")

    server.wait_for_termination()


if __name__ == "__main__":
    serve()
