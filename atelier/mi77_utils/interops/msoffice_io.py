from __future__ import annotations

from getpass import getpass
from io import BytesIO
from os import replace
from pathlib import Path
from tempfile import NamedTemporaryFile

from msoffcrypto import OfficeFile
from msoffcrypto.format.ooxml import OOXMLFile


def decrypt_msoffice(
    path: str | Path,
    *,
    password: str | None = None,
    save_to: str | Path | None = None,
) -> BytesIO:
    """
    Decrypts a Microsoft Office file into an in-memory binary stream.

    Parameters
    ----------
    path : str or pathlib.Path
        Path to the source Office file.
    password : str, optional
        Decryption password. Prompts interactively if not specified
        and the source file is encrypted.
    save_to : str or pathlib.Path, optional
        Destination path for persisting the decrypted content.

    Returns
    -------
    io.BytesIO
        Binary stream containing the decrypted file content,
        positioned at the beginning of the stream.

    Notes
    -----
    Unencrypted files are returned directly as binary streams
    without persistence to save_to.

    Supported file formats and encryption methods depend on
    the underlying msoffcrypto-tool library.

    Password prompting uses Python's getpass(), which requires
    a compatible interactive input environment. In some WSL
    environments, the prompt may not appear. Supply the password
    explicitly to avoid interactive prompting.
    """
    with open(path, "rb") as source:
        file = OfficeFile(source)

        if not file.is_encrypted():
            source.seek(0)
            return BytesIO(source.read())

        stream = BytesIO()

        file.load_key(
            password=password
            if password is not None
            else getpass(f"Password for {Path(path).name}: ")
        )

        file.decrypt(stream)

    stream.seek(0)

    if save_to:
        save_stream(stream, save_to)

    return stream


def encrypt_msoffice(
    path: str | Path,
    *,
    password: str | None = None,
    save_to: str | Path | None = None,
) -> BytesIO:
    """
    Encrypts a Microsoft Office OOXML file into an in-memory binary stream.

    Parameters
    ----------
    path : str or pathlib.Path
        Path to the source Office file.
    password : str, optional
        Encryption password. Prompts interactively if not specified.
    save_to : str or pathlib.Path, optional
        Destination path for persisting the encrypted content.

    Returns
    -------
    io.BytesIO
        Binary stream containing the encrypted file content,
        positioned at the beginning of the stream.

    Notes
    -----
    Encryption support is limited to OOXML formats and depends
    on the underlying msoffcrypto-tool library.

    Password prompting requires a compatible interactive input
    environment. Supply the password explicitly to avoid prompting.
    """
    with open(path, "rb") as source:
        file = OOXMLFile(source)
        stream = BytesIO()

        file.encrypt(
            password
            if password is not None
            else getpass(f"Password for {Path(path).name}: "),
            stream,
        )

    stream.seek(0)

    if save_to:
        save_stream(stream, save_to)

    return stream


def save_stream(
    stream: BytesIO,
    path: str | Path,
) -> Path:
    """
    Persists an in-memory binary stream through atomic file replacement.

    Parameters
    ----------
    stream : io.BytesIO
        Binary stream containing the data to persist.
    path : str or pathlib.Path
        Destination file path.

    Returns
    -------
    pathlib.Path
        Path to the persisted file.

    Notes
    -----
    Content is written to a temporary file in the destination
    directory before atomically replacing the destination file.

    The entire stream is persisted independently of its current
    position. Atomic replacement does not guarantee durability
    against power loss.
    """
    path = Path(path)
    temporary = None

    try:
        with NamedTemporaryFile(
            dir=path.parent,
            prefix=f".{path.name}.",
            delete=False,
        ) as file:
            temporary = Path(file.name)
            file.write(stream.getbuffer())

        replace(temporary, path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)

    return path