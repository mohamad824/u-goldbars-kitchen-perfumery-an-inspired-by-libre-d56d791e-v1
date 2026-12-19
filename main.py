TEXT = (
    "Lavender Suit — a Libre-inspired kitchen perfume, 30 g bottle (original blend)\n"
    "Top: lavender oil 1.80 g, mandarin oil 0.90 g, blackcurrant bud absolute 0.30 g, "
    "petitgrain oil 0.60 g. Heart: lavender oil 0.90 g, orange blossom absolute 0.45 g, "
    "jasmine absolute 0.45 g. Base: vanilla absolute 0.45 g, cedarwood oil 0.30 g, "
    "white musk accord 0.60 g, ambroxan 0.25 g. Perfumer's alcohol 23.00 g.\n"
    "Mix: weigh the base into a glass bottle, add heart, then top; swirl 1 minute, "
    "add alcohol, cap and shake 30 seconds. Macerate 14 days in a dark cupboard, "
    "shaking daily; rest 48 hours, then decant into a clean 30 ml spray bottle.\n"
    "Safety: patch-test one spray on the inner elbow and wait 24 hours before wearing; "
    "keep away from eyes, flames and broken skin."
)


def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
