"""Generated from Smithy shape ``com.amazonaws.directoryservice#DomainControllerIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_directory_service.types.domain_controller_id

DomainControllerIds: TypeAlias = list[
    "capo_directory_service.types.domain_controller_id.DomainControllerId"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DomainControllerIds) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DomainControllerIds) -> list:
    return list(value)
