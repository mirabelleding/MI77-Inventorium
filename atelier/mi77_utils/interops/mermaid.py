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
    Renders a Mermaid definition as SVG.

    Parameters
    ----------
    mermaid_str : str
        Mermaid diagram definition.
    svg_generation : bool, default True
        Whether to persist the rendered SVG to a file.
        If False, return the SVG content directly.
    output_path : str or pathlib.Path, optional
        Destination path of the generated SVG file.
        Defaults to mermaid_by_mi77.svg in the current working directory.
        Ignored when svg_generation is False.
    timeout : float or None, default 60
        Maximum rendering duration in seconds.
        None disables the timeout.

    Returns
    -------
    pathlib.Path or str
        Path to the generated SVG file if svg_generation is True;
        otherwise, the rendered SVG content.

    Raises
    ------
    RuntimeError
        If Mermaid CLI is not installed.
    subprocess.CalledProcessError
        If the rendering process fails.
    subprocess.TimeoutExpired
        If rendering exceeds the specified timeout.

    Notes
    -----
    Requires Mermaid CLI (mmdc) as an external dependency:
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
