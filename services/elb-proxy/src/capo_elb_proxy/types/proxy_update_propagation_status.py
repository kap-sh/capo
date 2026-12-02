"""Generated from Smithy shape ``com.amazonaws.elbproxy#ProxyUpdatePropagationStatus``."""

from typing import Literal, TypeAlias, cast

"""Whether the configuration submitted with a proxy update was applied to all proxy nodes."""
ProxyUpdatePropagationStatus: TypeAlias = Literal[
    "in-progress",
    "complete",
    "skipped",
    "failed",
    "cancelled",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ProxyUpdatePropagationStatus) -> str:
    return value


def deserialize_cbor(data: str) -> ProxyUpdatePropagationStatus:
    return cast(ProxyUpdatePropagationStatus, data)
