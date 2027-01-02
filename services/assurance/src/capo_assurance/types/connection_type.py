"""Generated from Smithy shape ``com.amazonaws.assurance#ConnectionType``."""

from typing import Literal, TypeAlias, cast

"""<p>The type of the environment connection.</p>"""
ConnectionType: TypeAlias = Literal[
    "s3",
    "github",
    "sharepoint",
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> ConnectionType:
    return cast(ConnectionType, data)
