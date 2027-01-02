"""Generated from Smithy shape ``com.amazonaws.elbproxy#ProxyType``."""

from typing import Literal, TypeAlias, cast

"""The type of proxy."""
ProxyType: TypeAlias = Literal["envoy",]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ProxyType) -> str:
    return value


def _deserialize_cbor(data: str) -> ProxyType:
    return cast(ProxyType, data)
