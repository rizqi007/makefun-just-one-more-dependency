"""One-line excuse: why an AI agent needs just one more dependency."""


def excuse() -> str:
    return (
        "It's one tiny helper package — ignore its 312 transitive friends; "
        "node_modules was feeling underpopulated."
    )


def main() -> None:
    print(excuse())


if __name__ == "__main__":
    main()
