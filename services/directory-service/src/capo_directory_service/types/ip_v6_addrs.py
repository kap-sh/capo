"""Generated from Smithy shape ``com.amazonaws.directoryservice#IpV6Addrs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_directory_service.types.ipv6_addr

IpV6Addrs: TypeAlias = list["capo_directory_service.types.ipv6_addr.Ipv6Addr"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> IpV6Addrs:
    return [item for item in data if item is not None]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> IpV6Addrs:
    return [item for item in data if item is not None]
