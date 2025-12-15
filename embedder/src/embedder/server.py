from concurrent import futures
import grpc


from embedder.pb.embeddings import embeddings_pb2, embeddings_pb2_grpc
from embedder.model import EmbeddingModel


class EmbederService(embeddings_pb2_grpc.EmbederServicer):
    def __init__(self, embedding_model=None):
        if embedding_model:
            self.model = embedding_model
        else:
            self.model = EmbeddingModel()

    def GetEmbedding(self, request, context):
        query = request.query

        # This should be a vector of floats
        res = self.model.get_embedding(query)
        print(query)
        print(res)

        return embeddings_pb2.EmbeddingReply(embedding=res)


def serve(host: str = "0.0.0.0", port: int = 50051) -> None:
    """
    Create and start the gRPC server.
    """
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))

    embeddings_pb2_grpc.add_EmbederServicer_to_server(EmbederService(), server)

    server.add_insecure_port(f"{host}:{port}")
    server.start()
    print(f"Embeder gRPC server listening on {host}:{port}")
    server.wait_for_termination()


if __name__ == "__main__":
    serve()
