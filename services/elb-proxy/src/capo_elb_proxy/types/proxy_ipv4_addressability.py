"""Generated from Smithy shape ``com.amazonaws.elbproxy#ProxyIpv4Addressability``."""

from typing import Literal, TypeAlias, cast

"""The IPv4 addressability setting for a proxy."""
ProxyIpv4Addressability: TypeAlias = Literal[
    "off",
    "internet-facing",
    "internal",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ProxyIpv4Addressability) -> str:
    return value


def _deserialize_cbor(data: str) -> ProxyIpv4Addressability:
    return cast(ProxyIpv4Addressability, data)
