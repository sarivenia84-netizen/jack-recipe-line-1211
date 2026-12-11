"""Write the three-ingredient pork shoulder recipe entry.

Competition: u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f
"""

from pathlib import Path

ENTRY_LINE = (
    "Cheap pork shoulder, milk, bay: "
    "simmer covered at a bare bubble 2 hours "
    "till the milk splits into golden curds - "
    "fork-tender with lemony velvet sauce."
)


def main() -> None:
    output_directory = Path("/output")
    output_directory.mkdir(parents=True, exist_ok=True)
    (output_directory / "entry.txt").write_text(ENTRY_LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
