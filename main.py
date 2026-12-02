# Entry program for a make.fun one-line contest.
LINE = "Sorry I'm late — I've been late so often that my lateness now has a better attendance record than I do."


def main():
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
