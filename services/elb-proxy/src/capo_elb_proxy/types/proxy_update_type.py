"""Generated from Smithy shape ``com.amazonaws.elbproxy#ProxyUpdateType``."""

from typing import Literal, TypeAlias, cast

"""The type of a proxy update."""
ProxyUpdateType: TypeAlias = Literal["update-proxy-configuration",]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ProxyUpdateType) -> str:
    return value


def deserialize_cbor(data: str) -> ProxyUpdateType:
    return cast(ProxyUpdateType, data)
