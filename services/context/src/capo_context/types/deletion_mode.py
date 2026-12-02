"""Generated from Smithy shape ``com.amazonaws.context#DeletionMode``."""

from typing import Literal, TypeAlias, cast

"""<p>What happens to the connectivity resources behind a connection when you delete it. Agent context content and source data are never affected.</p>"""
DeletionMode: TypeAlias = Literal[
    "RETAIN",
    "DELETE",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DeletionMode) -> str:
    return value


def deserialize_cbor(data: str) -> DeletionMode:
    return cast(DeletionMode, data)
