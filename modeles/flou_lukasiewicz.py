class Lukasiewicz:

    def search(self, query, documents):

        results = []

        words = query.split()

        for i, doc in enumerate(documents):

            score = 0

            for w in words:

                if w in doc:
                    score += 1
                else:
                    score += 0.5

            results.append((i, score))

        return results
