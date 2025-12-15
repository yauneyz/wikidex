from model2vec import StaticModel


class EmbeddingModel:
    def __init__(self):
        self.model = StaticModel.from_pretrained("minishlab/potion-multilingual-128M")

    def get_embedding(self, query):
        embeddings = self.model.encode(query)
        return embeddings
