"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#MskCompression``."""

from typing import Literal, TypeAlias, cast

"""<p>Producer compression codec.</p>"""
MskCompression: TypeAlias = Literal[
    "NONE",
    "GZIP",
    "SNAPPY",
    "LZ4",
    "ZSTD",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: MskCompression) -> str:
    return value


def _deserialize_cbor(data: str) -> MskCompression:
    return cast(MskCompression, data)
