
"""Benchmark the Braille translation engine using representative inputs."""

from statistics import median
from time import perf_counter

from braille.translator import translate_text


SAMPLES = {
    "Short text": "Hello world!",
    "Long text": (
        "Accessibility makes information more inclusive. "
        "Technology can help people communicate, learn, and participate. "
    ) * 100,
    "Numbers and punctuation": "The total is 3,500. The result is 8.93!",
    "Contractions": (
        "but can do every from go have just knowledge like more "
        "not people quite rather so that us very it you as will"
    ) * 20,
}

REPEATS = 7
WARMUP_ITERATIONS = 20
TARGET_CHARACTERS_PER_BATCH = 100_000


def benchmark_translation(text: str) -> tuple[float, int, int]:
    """Return median time, output cell count, and iterations per batch."""

    iterations = max(1, TARGET_CHARACTERS_PER_BATCH // len(text))

    for _ in range(WARMUP_ITERATIONS):
        translate_text(text)

    batch_times = []
    result = []

    for _ in range(REPEATS):
        start = perf_counter()

        for _ in range(iterations):
            result = translate_text(text)

        elapsed = perf_counter() - start
        batch_times.append(elapsed / iterations)

    output_cell_count = sum(cell is not None for cell in result)
    median_ms = median(batch_times) * 1_000

    return median_ms, output_cell_count, iterations


def main() -> None:
    print("Braille Translation Benchmark")
    print(f"Measured batches: {REPEATS}")
    print(f"Warm-up iterations: {WARMUP_ITERATIONS}")
    print("-" * 60)

    for name, text in SAMPLES.items():
        median_ms, output_cells, iterations = benchmark_translation(text)

        print(f"\n{name}")
        print(f"Input characters: {len(text)}")
        print(f"Iterations per batch: {iterations}")
        print(f"Output Braille cells: {output_cells}")
        print(f"Median time per translation: {median_ms:.4f} ms")


if __name__ == "__main__":
    main()
