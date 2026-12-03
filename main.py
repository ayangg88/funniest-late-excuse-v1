from pathlib import Path

output = Path("/output")
output.mkdir(parents=True, exist_ok=True)
(output / "entry.txt").write_text(
    "A flock of pigeons unionised on my windshield and demanded better breadcrumbs before they'd move.\n",
    encoding="utf-8",
)
