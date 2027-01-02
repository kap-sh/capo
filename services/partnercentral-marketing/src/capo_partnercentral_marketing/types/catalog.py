"""Generated from Smithy shape ``com.amazonaws.partnercentralmarketing#Catalog``."""

from typing import Literal, TypeAlias

"""Catalog shape."""
Catalog: TypeAlias = Literal[
    "AWS",
    "Sandbox",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: Catalog) -> str:
    return value
