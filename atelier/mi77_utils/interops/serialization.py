import re


def encode(
    data: str | bytes,
    encoding: str | None = None,
) -> str:
    """
    Returns an escaped hexadecimal representation of textual or binary data.

    Parameters
    ----------
    data : str or bytes
        Textual or binary data to encode.
    encoding : str, optional
        Character encoding applied to string input.
        Ignored when the input is already a bytes instance.

    Returns
    -------
    str
        Escaped hexadecimal representation of the underlying byte sequence.

    Raises
    ------
    ValueError
        If string input is provided without specifying an encoding.
    UnicodeEncodeError
        If the input contains characters unsupported by the specified encoding.
    """
    if isinstance(data, str):
        if encoding is None:
            raise ValueError("Encoding must be specified for string input.")

        data = data.encode(encoding)

    return "".join(
        f"\\x{byte:02x}"
        for byte in data
    )


def decode(
    data: str,
    encoding: str | None = None,
) -> str | bytes:
    """
    Reconstructs textual or binary data from an escaped hexadecimal
    representation.

    Parameters
    ----------
    data : str
        Escaped hexadecimal representation of a byte sequence.
    encoding : str, optional
        Character encoding applied to the reconstructed bytes.
        None retains the raw byte representation.

    Returns
    -------
    str or bytes
        Decoded string if an encoding is specified; otherwise, raw bytes.

    Raises
    ------
    ValueError
        If the input is not a valid escaped hexadecimal sequence.
    UnicodeDecodeError
        If the reconstructed bytes are incompatible with the specified encoding.
    """
    if not re.fullmatch(r"(?:\\x[0-9a-fA-F]{2})*", data):
        raise ValueError("Invalid escaped hexadecimal sequence.")

    binary = bytes.fromhex(data.replace("\\x", ""))

    return (
        binary
        if encoding is None
        else binary.decode(encoding)
    )