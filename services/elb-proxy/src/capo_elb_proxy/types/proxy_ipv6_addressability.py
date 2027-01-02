"""Generated from Smithy shape ``com.amazonaws.elbproxy#ProxyIpv6Addressability``."""

from typing import Literal, TypeAlias, cast

"""The IPv6 addressability setting for a proxy."""
ProxyIpv6Addressability: TypeAlias = Literal[
    "off",
    "internet-facing",
    "internal",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ProxyIpv6Addressability) -> str:
    return value


def _deserialize_cbor(data: str) -> ProxyIpv6Addressability:
    return cast(ProxyIpv6Addressability, data)
