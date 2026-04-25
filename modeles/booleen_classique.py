class BooleanClassique:

    def search(self, query, documents):

        results = []

        words = query.split()

        for i, doc in enumerate(documents):

            score = 0

            for w in words:

                if w in doc:

                    score += 1

            if score > 0:

                results.append(
                    (i, score)
                )

        return sorted(
            results,
            key=lambda x: x[1],
            reverse=True
        )