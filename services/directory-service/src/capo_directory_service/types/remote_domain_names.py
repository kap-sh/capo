"""Generated from Smithy shape ``com.amazonaws.directoryservice#RemoteDomainNames``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_directory_service.types.remote_domain_name

RemoteDomainNames: TypeAlias = list[
    "capo_directory_service.types.remote_domain_name.RemoteDomainName"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RemoteDomainNames) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RemoteDomainNames) -> list:
    return list(value)
