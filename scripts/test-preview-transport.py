#!/usr/bin/env python3
"""Exercise binary preview framing without SSH, Angular or server changes."""
from __future__ import annotations

import hashlib
import io
import tempfile
import unittest
from pathlib import Path

import preview_package
from preview_transport import (
    CHUNK_SIZE, HEADER, MAGIC, MAX_ARCHIVE, MAX_MANIFEST,
    FrameHeader, TransportError, read_frame, read_header, read_payload,
    write_frame,
)

MANIFEST = b'{"test":true}\n'
ARCHIVE = b'PK\x00\xff\r\n' * (CHUNK_SIZE // 6 + 3)


class ShortReader(io.BytesIO):
    """Simulate a pipe returning fewer bytes than requested."""

    def read(self, size: int = -1) -> bytes:
        return super().read(min(size, 17) if size >= 0 else size)


class ShortWriter(io.BytesIO):
    """Simulate a stream accepting only part of each write."""

    def write(self, data: bytes) -> int:
        return super().write(data[:19])


class BrokenWriter(io.BytesIO):
    """Simulate a stream that cannot make progress."""

    def write(self, data: bytes) -> int:
        return 0


def frame(manifest: bytes = MANIFEST, archive: bytes = ARCHIVE) -> bytes:
    """Generate an in-memory frame for a test."""
    output = io.BytesIO()
    write_frame(output, manifest, archive)
    return output.getvalue()


def receive(data: bytes, reader=io.BytesIO) -> tuple[FrameHeader, bytes, bytes]:
    """Receive a frame and return its header and verified payloads."""
    manifest, archive = io.BytesIO(), io.BytesIO()
    header = read_frame(reader(data), manifest, archive)
    return header, manifest.getvalue(), archive.getvalue()


class PreviewTransportTests(unittest.TestCase):
    """Validate successful framing and adversarial input boundaries."""

    def test_round_trip_binary(self) -> None:
        header, manifest, archive = receive(frame())
        self.assertEqual(MANIFEST, manifest)
        self.assertEqual(ARCHIVE, archive)
        self.assertEqual(len(MANIFEST), header.manifest_size)
        self.assertEqual(len(ARCHIVE), header.archive_size)
        self.assertEqual(hashlib.sha256(MANIFEST).digest(), header.manifest_sha256)
        self.assertEqual(hashlib.sha256(ARCHIVE).digest(), header.archive_sha256)

    def test_short_reads(self) -> None:
        _, manifest, archive = receive(frame(), ShortReader)
        self.assertEqual(MANIFEST, manifest)
        self.assertEqual(ARCHIVE, archive)

    def test_short_writes(self) -> None:
        output = ShortWriter()
        write_frame(output, MANIFEST, ARCHIVE)
        self.assertEqual(frame(), output.getvalue())

    def test_header_layout_and_package_limits(self) -> None:
        self.assertEqual(80, HEADER.size)
        self.assertEqual(MAGIC, frame()[:8])
        self.assertEqual(preview_package.MAX_MANIFEST, MAX_MANIFEST)
        self.assertEqual(preview_package.MAX_BYTES + 2 * 1024 * 1024, MAX_ARCHIVE)

    def test_maximum_lengths_header(self) -> None:
        header = FrameHeader(MAX_MANIFEST, MAX_ARCHIVE, bytes(32), bytes(32))
        self.assertEqual(header, read_header(io.BytesIO(header.pack())))

    def test_minimum_lengths(self) -> None:
        _, manifest, archive = receive(frame(b'x', b'y'))
        self.assertEqual((b'x', b'y'), (manifest, archive))

    def test_empty_manifest(self) -> None:
        with self.assertRaises(TransportError):
            frame(b'', ARCHIVE)

    def test_empty_archive(self) -> None:
        with self.assertRaises(TransportError):
            frame(MANIFEST, b'')

    def test_oversized_manifest_header(self) -> None:
        raw = HEADER.pack(MAGIC, MAX_MANIFEST + 1, 1, bytes(32), bytes(32))
        with self.assertRaises(TransportError):
            read_header(io.BytesIO(raw))

    def test_oversized_archive_header(self) -> None:
        raw = HEADER.pack(MAGIC, 1, MAX_ARCHIVE + 1, bytes(32), bytes(32))
        with self.assertRaises(TransportError):
            read_header(io.BytesIO(raw))

    def test_zero_declared_lengths(self) -> None:
        for lengths in ((0, 1), (1, 0), (0, 0)):
            with self.subTest(lengths=lengths):
                raw = HEADER.pack(MAGIC, *lengths, bytes(32), bytes(32))
                with self.assertRaises(TransportError):
                    read_header(io.BytesIO(raw))

    def test_invalid_magic(self) -> None:
        with self.assertRaises(TransportError):
            receive(b'VOIDPRV2' + frame()[8:])

    def test_truncated_header(self) -> None:
        for length in (0, 1, HEADER.size - 1):
            with self.subTest(length=length), self.assertRaises(TransportError):
                receive(frame()[:length])

    def test_truncated_manifest(self) -> None:
        with self.assertRaises(TransportError):
            receive(frame()[:HEADER.size + len(MANIFEST) - 1])

    def test_truncated_archive(self) -> None:
        with self.assertRaises(TransportError):
            receive(frame()[:-1])

    def test_corrupted_manifest(self) -> None:
        data = bytearray(frame())
        data[HEADER.size] ^= 1
        with self.assertRaisesRegex(TransportError, 'Manifest SHA-256 mismatch'):
            receive(bytes(data))

    def test_corrupted_archive(self) -> None:
        data = bytearray(frame())
        data[-1] ^= 1
        with self.assertRaisesRegex(TransportError, 'Archive SHA-256 mismatch'):
            receive(bytes(data))

    def test_trailing_byte(self) -> None:
        with self.assertRaisesRegex(TransportError, 'trailing data'):
            receive(frame() + b'x')

    def test_second_frame_rejected(self) -> None:
        with self.assertRaisesRegex(TransportError, 'trailing data'):
            receive(frame() + frame())

    def test_split_header_payload(self) -> None:
        source = io.BytesIO(frame())
        header = read_header(source)
        manifest, archive = ShortWriter(), ShortWriter()
        read_payload(source, header, manifest, archive)
        self.assertEqual(MANIFEST, manifest.getvalue())
        self.assertEqual(ARCHIVE, archive.getvalue())

    def test_invalid_header_object(self) -> None:
        for header in (
            FrameHeader(0, 1, bytes(32), bytes(32)),
            FrameHeader(True, 1, bytes(32), bytes(32)),
            FrameHeader(1, 1, bytes(31), bytes(32)),
        ):
            with self.subTest(header=header), self.assertRaises(TransportError):
                read_payload(io.BytesIO(b''), header, io.BytesIO(), io.BytesIO())

    def test_broken_writer(self) -> None:
        with self.assertRaises(TransportError):
            write_frame(BrokenWriter(), MANIFEST, ARCHIVE)
        with self.assertRaises(TransportError):
            read_frame(io.BytesIO(frame()), BrokenWriter(), io.BytesIO())

    def test_existing_package_compatibility(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp).resolve()
            original = root / 'original'
            received = root / 'received'
            received.mkdir()
            source = {
                'commit': 'a' * 40, 'dirty': False, 'version': '0.1.0',
                'lockSha256': 'b' * 64,
            }
            preview_package.create_package(
                original, {'index.html': b'<html>preview</html>'}, source,
            )
            data = frame(
                (original / preview_package.MANIFEST).read_bytes(),
                (original / preview_package.ARCHIVE).read_bytes(),
            )
            with (
                (received / preview_package.MANIFEST).open('wb') as manifest,
                (received / preview_package.ARCHIVE).open('wb') as archive,
            ):
                read_frame(io.BytesIO(data), manifest, archive)
            self.assertEqual(
                preview_package.verify_package(original, 'a' * 40, True),
                preview_package.verify_package(received, 'a' * 40, True),
            )


if __name__ == '__main__':
    unittest.main(verbosity=2)
