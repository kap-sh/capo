"""Generated from Smithy shape ``com.amazonaws.assurance#ResourceAccessType``."""

from typing import Literal, TypeAlias, cast

"""<p>Specifies whether the agent read from or wrote to a resource.</p>"""
ResourceAccessType: TypeAlias = Literal[
    "WRITE",
    "READ",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ResourceAccessType) -> str:
    return value


def deserialize_cbor(data: str) -> ResourceAccessType:
    return cast(ResourceAccessType, data)
