"""Generated from Smithy shape ``com.amazonaws.directoryservice#CidrIps``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_directory_service.types.cidr_ip

CidrIps: TypeAlias = list["capo_directory_service.types.cidr_ip.CidrIp"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CidrIps) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CidrIps) -> list:
    return list(value)
