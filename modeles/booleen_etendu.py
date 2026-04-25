class BooleanEtendu:

    def search(self, query, documents):

        words = query.lower().split()

        results = []

        for i, doc in enumerate(documents):

            doc = doc.lower()

            score = sum(
                1 for w in words if w in doc
            )

            results.append((i, score))

        return sorted(
            results,
            key=lambda x: x[1],
            reverse=True
        )