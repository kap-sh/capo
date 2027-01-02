"""Generated from Smithy shape ``com.amazonaws.kiroadmin#ExternalIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kiro_admin.types.external_id

ExternalIds: TypeAlias = list["capo_kiro_admin.types.external_id.ExternalId"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ExternalIds) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ExternalIds) -> list:
    return list(value)
