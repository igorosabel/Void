#!/usr/bin/env python3
"""Binary framing for restricted Void preview uploads (not publication)."""
from __future__ import annotations

import hashlib
import hmac
import struct
from dataclasses import dataclass
from typing import BinaryIO

MAGIC = b'VOIDPRV1'
HEADER = struct.Struct('>8sII32s32s')
MAX_MANIFEST = 2 * 1024 * 1024
MAX_ARCHIVE = 66 * 1024 * 1024
CHUNK_SIZE = 64 * 1024


class TransportError(ValueError):
    """The input or output violates the preview transport contract."""


@dataclass(frozen=True)
class FrameHeader:
    """Lengths and SHA-256 digests of the two transmitted files."""

    manifest_size: int
    archive_size: int
    manifest_sha256: bytes
    archive_sha256: bytes

    def validate(self) -> None:
        """Reject invalid lengths or digest fields before using them."""
        if type(self.manifest_size) is not int or not 1 <= self.manifest_size <= MAX_MANIFEST:
            raise TransportError('Invalid manifest length')
        if type(self.archive_size) is not int or not 1 <= self.archive_size <= MAX_ARCHIVE:
            raise TransportError('Invalid archive length')
        for digest in (self.manifest_sha256, self.archive_sha256):
            if not isinstance(digest, bytes) or len(digest) != 32:
                raise TransportError('Invalid SHA-256 digest')

    def pack(self) -> bytes:
        """Return the fixed-length, network-byte-order header."""
        self.validate()
        return HEADER.pack(
            MAGIC, self.manifest_size, self.archive_size,
            self.manifest_sha256, self.archive_sha256,
        )


def _read_exact(source: BinaryIO, size: int) -> bytes:
    """Read exactly size bytes, including from streams with short reads."""
    result = bytearray()
    while len(result) < size:
        chunk = source.read(size - len(result))
        if not chunk:
            raise TransportError('Unexpected end of frame')
        result.extend(chunk)
    return bytes(result)


def _write_exact(destination: BinaryIO, data: bytes) -> None:
    """Write all data, handling short writes without dropping bytes."""
    view = memoryview(data)
    while view:
        count = destination.write(view)
        if count is None or not 0 < count <= len(view):
            raise TransportError('Incomplete frame write')
        view = view[count:]


def write_frame(destination: BinaryIO, manifest: bytes, archive: bytes) -> FrameHeader:
    """Write one complete frame from immutable file snapshots.

    The caller must enforce file bounds before reading snapshots and close
    the SSH input stream after sending. This function does not authorize or
    validate the contents of the package.
    """
    if not isinstance(manifest, bytes) or not 1 <= len(manifest) <= MAX_MANIFEST:
        raise TransportError('Invalid manifest snapshot')
    if not isinstance(archive, bytes) or not 1 <= len(archive) <= MAX_ARCHIVE:
        raise TransportError('Invalid archive snapshot')
    header = FrameHeader(
        len(manifest), len(archive),
        hashlib.sha256(manifest).digest(),
        hashlib.sha256(archive).digest(),
    )
    _write_exact(destination, header.pack())
    _write_exact(destination, manifest)
    _write_exact(destination, archive)
    return header


def read_header(source: BinaryIO) -> FrameHeader:
    """Read and validate the header before processing any payload."""
    magic, manifest_size, archive_size, manifest_sha, archive_sha = HEADER.unpack(
        _read_exact(source, HEADER.size)
    )
    if magic != MAGIC:
        raise TransportError('Unsupported frame magic or version')
    header = FrameHeader(manifest_size, archive_size, manifest_sha, archive_sha)
    header.validate()
    return header


def _copy_verified(
    source: BinaryIO, destination: BinaryIO, size: int, expected: bytes, label: str,
) -> None:
    """Copy one bounded payload and compare its SHA-256 digest."""
    remaining = size
    digest = hashlib.sha256()
    while remaining:
        chunk = _read_exact(source, min(CHUNK_SIZE, remaining))
        digest.update(chunk)
        _write_exact(destination, chunk)
        remaining -= len(chunk)
    if not hmac.compare_digest(digest.digest(), expected):
        raise TransportError(f'{label} SHA-256 mismatch')


def read_payload(
    source: BinaryIO, header: FrameHeader,
    manifest_output: BinaryIO, archive_output: BinaryIO,
) -> None:
    """Receive one frame into temporary outputs, rejecting surplus bytes.

    Outputs may be incomplete on error; callers must discard them on any
    failure and must not expose them before all checks succeed. Reading the
    final EOF is intentional; a server must impose an overall deadline.
    """
    header.validate()
    _copy_verified(
        source, manifest_output, header.manifest_size,
        header.manifest_sha256, 'Manifest',
    )
    _copy_verified(
        source, archive_output, header.archive_size,
        header.archive_sha256, 'Archive',
    )
    if source.read(1) != b'':
        raise TransportError('Unexpected trailing data')


def read_frame(
    source: BinaryIO, manifest_output: BinaryIO, archive_output: BinaryIO,
) -> FrameHeader:
    """Read the fixed header and exactly one complete verified frame."""
    header = read_header(source)
    read_payload(source, header, manifest_output, archive_output)
    return header
