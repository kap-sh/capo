"""Generated from Smithy shape ``com.amazonaws.assurance#ConnectionStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The current lifecycle state of the environment connection.</p>"""
ConnectionStatus: TypeAlias = Literal[
    "ACTIVE",
    "PENDING",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ConnectionStatus) -> str:
    return value


def deserialize_cbor(data: str) -> ConnectionStatus:
    return cast(ConnectionStatus, data)
