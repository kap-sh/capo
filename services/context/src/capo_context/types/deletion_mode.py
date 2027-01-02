"""Generated from Smithy shape ``com.amazonaws.context#DeletionMode``."""

from typing import Literal, TypeAlias

"""<p>What happens to the connectivity resources behind a connection when you delete it. Agent context content and source data are never affected.</p>"""
DeletionMode: TypeAlias = Literal[
    "RETAIN",
    "DELETE",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeletionMode) -> str:
    return value
