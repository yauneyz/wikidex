
syntax = "proto3";

package embeddings;

service Embeder {
  rpc GetEmbedding (EmbeddingRequest) returns (EmbeddingReply) {}
}

message EmbeddingRequest {
  string query = 1;
}

message EmbeddingReply {
  string embedding = 1;
}
