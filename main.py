from pathlib import Path

# Output contract: exactly one sentence, 1-199 chars, plus a trailing
# newline. The excuse text below must stay byte-identical.
output = Path("/output")
output.mkdir(parents=True, exist_ok=True)
(output / "entry.txt").write_text(
    "A flock of pigeons unionised on my windshield and demanded better breadcrumbs before they'd move.\n",
    encoding="utf-8",
)
