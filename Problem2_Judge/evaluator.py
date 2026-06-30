
def evaluate(result):
    """
    Prints the evaluation scores returned by the judge.
    """

    print("\nEvaluation Report")
    print("-" * 30)

    for key, value in result.items():
        print(f"{key.capitalize()}: {value}")


if __name__ == "__main__":
    sample = {
        "correctness": 9,
        "clarity": 8,
        "relevance": 9,
        "overall": 9
    }

    evaluate(sample)