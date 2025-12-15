import pytest
import grpc
from grpc_testing import server_from_dictionary, strict_real_time

from embedder.server import EmbederService
from embedder.model import EmbeddingModel
from embedder.pb.embeddings import embeddings_pb2, embeddings_pb2_grpc


class TestEmbederService:
    """Unit tests for the EmbederService gRPC server."""

    @pytest.fixture
    def grpc_servicer(self):
        """Create an instance of the EmbederService."""
        return EmbederService()

    @pytest.fixture
    def grpc_server(self, grpc_servicer):
        """Create a test gRPC server channel."""
        servicers = {
            embeddings_pb2.DESCRIPTOR.services_by_name["Embeder"]: grpc_servicer
        }
        return server_from_dictionary(servicers, strict_real_time())

    def test_get_embedding_responds_to_basic_query(self, grpc_server):
        """Test that GetEmbedding can respond to a basic query."""
        # Create a test request
        request = embeddings_pb2.EmbeddingRequest(query="test query")

        # Get the RPC method
        method = grpc_server.invoke_unary_unary(
            method_descriptor=(
                embeddings_pb2.DESCRIPTOR.services_by_name["Embeder"].methods_by_name[
                    "GetEmbedding"
                ]
            ),
            invocation_metadata={},
            request=request,
            timeout=1,
        )

        # Get the response
        response, trailing_metadata, code, details = method.termination()

        # Verify the RPC completed successfully
        assert code == grpc.StatusCode.OK, f"RPC failed with code {code}: {details}"

        # Verify we got a response
        assert response is not None

        # Since GetEmbedding is not implemented yet, it will return an empty string
        # Update this assertion when you implement the actual embedding logic
        assert isinstance(response, embeddings_pb2.EmbeddingReply)

    def test_get_embedding_with_empty_query(self, grpc_server):
        """Test that GetEmbedding handles an empty query."""
        request = embeddings_pb2.EmbeddingRequest(query="")

        method = grpc_server.invoke_unary_unary(
            method_descriptor=(
                embeddings_pb2.DESCRIPTOR.services_by_name["Embeder"].methods_by_name[
                    "GetEmbedding"
                ]
            ),
            invocation_metadata={},
            request=request,
            timeout=1,
        )

        response, trailing_metadata, code, details = method.termination()

        # Should still complete successfully
        assert code == grpc.StatusCode.OK
        assert response is not None
