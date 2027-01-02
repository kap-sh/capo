"""Generated from Smithy shape ``com.amazonaws.directoryservice#TrustIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_directory_service.types.trust_id

TrustIds: TypeAlias = list["capo_directory_service.types.trust_id.TrustId"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TrustIds) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TrustIds) -> list:
    return list(value)
