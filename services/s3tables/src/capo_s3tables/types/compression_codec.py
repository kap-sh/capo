"""Generated from Smithy shape ``com.amazonaws.s3tables#CompressionCodec``."""

from typing import Literal, TypeAlias

CompressionCodec: TypeAlias = Literal[
    "zstd",
    "snappy",
    "gzip",
    "uncompressed",
]


# --- restJson1 ser/de ---
def _serialize_json(value: CompressionCodec) -> str:
    return value
