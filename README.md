# Regex 101: code examples

Runnable examples, mini projects and exercise solutions for the book
*Regex 101: Regular Expressions from First Match to Real-World Mastery* by Amit Sharma.

## Quick start

You need Python 3.12+ and [uv](https://docs.astral.sh/uv/). Optional: Node.js 24+ for the JavaScript examples, PHP 8+, .NET 10+ and Rust for Chapter 19, and Docker for the PostgreSQL and MySQL examples in Chapter 18:

```
docker compose up -d --wait
```

```
git clone https://github.com/amitworx/regex-101
cd regex-101
uv sync
uv run python chapters/ch01-first-match/first_search.py
```

## Layout

- `chapters/chNN-topic/`: every listing printed in chapter NN. Each listing has a `.out` file with its exact expected output.
- `chapters/chNN-topic/solutions/`: exercise solutions that check themselves.
- `tests/`: runs every listing and compares it with its `.out` file.

## Run the tests

```
uv run pytest
```

Listings that need a tool you don't have (Node, Bash, PHP, .NET, Rust, or the Docker databases) are skipped.

## License

MIT. See `LICENSE`.
