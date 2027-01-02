"""Generated from Smithy shape ``com.amazonaws.directoryservice#CustomerDnsIps``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_directory_service.types.ip_addr

CustomerDnsIps: TypeAlias = list["capo_directory_service.types.ip_addr.IpAddr"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CustomerDnsIps) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> CustomerDnsIps:
    return [item for item in data if item is not None]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CustomerDnsIps) -> list:
    return list(value)


def _deserialize_cbor(data: list) -> CustomerDnsIps:
    return [item for item in data if item is not None]
