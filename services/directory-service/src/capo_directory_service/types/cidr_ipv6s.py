"""Generated from Smithy shape ``com.amazonaws.directoryservice#CidrIpv6s``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_directory_service.types.cidr_ipv6

CidrIpv6s: TypeAlias = list["capo_directory_service.types.cidr_ipv6.CidrIpv6"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CidrIpv6s) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CidrIpv6s) -> list:
    return list(value)
