from concurrent import futures
import grpc


from embedder.pb.embeddings import embeddings_pb2, embeddings_pb2_grpc


class EmbederService(embeddings_pb2_grpc.EmbederServicer):

    def GetEmbedding(self, request, context):
        pass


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
