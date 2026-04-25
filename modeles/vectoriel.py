import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.metrics.pairwise import euclidean_distances

class Vectoriel:

    # COSINUS
    def cosine(self, query_vec, matrix):

        sims = cosine_similarity(
            query_vec,
            matrix
        )

        return sims[0]


    # PRODUIT SCALAIRE
    def produit_scalaire(self, query_vec, matrix):

        return (
            query_vec @ matrix.T
        ).toarray()[0]


    # EUCLIDIENNE
    def euclidienne(self, query_vec, matrix):

        dist = euclidean_distances(
            query_vec,
            matrix
        )


        scores = -dist[0]

        return scores


    # JACCARD
    def jaccard(self, query_vec, matrix):

        A = matrix.toarray()
        B = query_vec.toarray()

        intersection = np.minimum(A, B).sum(axis=1)

        union = np.maximum(A, B).sum(axis=1)

        return intersection / (union + 1e-9)


    # DICE
    def dice(self, query_vec, matrix):

        A = matrix.toarray()
        B = query_vec.toarray()

        intersection = np.minimum(A, B).sum(axis=1)

        return (2 * intersection) / (
            A.sum(axis=1) + B.sum() + 1e-9
        )


    # OVERLAP
    def overlap(self, query_vec, matrix):

        A = matrix.toarray()
        B = query_vec.toarray()

        intersection = np.minimum(A, B).sum(axis=1)

        return intersection / (
            np.minimum(A.sum(axis=1), B.sum()) + 1e-9
        )