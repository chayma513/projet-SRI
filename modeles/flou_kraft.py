class Kraft:

    def search(self, query, documents):

        results = []

        words = set(query.split())

        for i, doc in enumerate(documents):

            score = len(
                words &
                set(doc.split())
            )

            results.append((i, score))

        return results