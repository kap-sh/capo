"""Generated from Smithy shape ``com.amazonaws.elbproxy#ProxyUpdateValidationStatus``."""

from typing import Literal, TypeAlias, cast

"""Whether the configuration submitted with a proxy update works."""
ProxyUpdateValidationStatus: TypeAlias = Literal[
    "not-validated",
    "valid",
    "invalid",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ProxyUpdateValidationStatus) -> str:
    return value


def deserialize_cbor(data: str) -> ProxyUpdateValidationStatus:
    return cast(ProxyUpdateValidationStatus, data)
