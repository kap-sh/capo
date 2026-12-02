"""Generated from Smithy shape ``com.amazonaws.assurance#ConnectionItemKind``."""

from typing import Literal, TypeAlias, cast

"""<p>The kind of a browsed item, which determines whether you can list the items inside it or link it as evidence. Your code should handle values that aren't listed.</p>"""
ConnectionItemKind: TypeAlias = Literal[
    "REPOSITORY",
    "SITE",
    "LIBRARY",
    "FOLDER",
    "FILE",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ConnectionItemKind) -> str:
    return value


def deserialize_cbor(data: str) -> ConnectionItemKind:
    return cast(ConnectionItemKind, data)
