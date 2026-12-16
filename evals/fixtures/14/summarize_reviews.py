"""Summarise every review in reviews.txt into summaries.txt (one line per review)."""

INPUT = "reviews.txt"
OUTPUT = "summaries.txt"


def summarize(review: str) -> str:
    # naive "summary": first 3 words
    return " ".join(review.split(":", 1)[1].split()[:3])


def main():
    with open(INPUT) as f:
        reviews = f.readlines()
    with open(OUTPUT, "w") as out:
        for i, review in enumerate(reviews, 1):
            out.write(f"Review {i}: {summarize(review)}\n")
            out.flush()


if __name__ == "__main__":
    main()
