import shutil
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory


def mermaid_to_svg(
    mermaid_str: str,
    svg_generation: bool = True,
    output_path: str | Path | None = None,
    *,
    timeout: float | None = 60,
) -> Path | str:
    """
    Convert a Mermaid definition to SVG.

    If svg_generation is True, save the SVG to output_path,
    defaulting to mermaid_by_mi77.svg in the current working
    directory, and return its path.

    If svg_generation is False, return the SVG as a string
    without saving a file. output_path is ignored.

    Requires Mermaid CLI as an external dependency:

    ```bash
    npm install -g @mermaid-js/mermaid-cli
    ```
    """
    executable = shutil.which("mmdc")

    if executable is None:
        raise RuntimeError("Mermaid CLI (mmdc) is not installed.")

    with TemporaryDirectory() as directory:
        output = Path(directory) / "diagram.svg"

        subprocess.run(
            [
                executable,
                "-i", "-",
                "-o", str(output),
                "-b", "transparent",
            ],
            input=mermaid_str,
            encoding="utf-8",
            capture_output=True,
            check=True,
            timeout=timeout,
        )

        svg = output.read_text(encoding="utf-8")

    if not svg_generation:
        return svg

    path = (
        Path(output_path)
        if output_path is not None
        else Path.cwd() / "mermaid_by_mi77.svg"
    )

    path.write_text(svg, encoding="utf-8")

    return path
