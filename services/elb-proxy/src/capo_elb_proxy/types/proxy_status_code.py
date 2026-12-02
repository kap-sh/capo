"""Generated from Smithy shape ``com.amazonaws.elbproxy#ProxyStatusCode``."""

from typing import Literal, TypeAlias, cast

"""The status code of a proxy."""
ProxyStatusCode: TypeAlias = Literal[
    "action-required",
    "active",
    "create-failed",
    "create-in-progress",
    "deleted",
    "delete-in-progress",
    "update-in-progress",
    "cancel-update-in-progress",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ProxyStatusCode) -> str:
    return value


def deserialize_cbor(data: str) -> ProxyStatusCode:
    return cast(ProxyStatusCode, data)
