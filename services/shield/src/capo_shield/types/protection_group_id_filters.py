"""Generated from Smithy shape ``com.amazonaws.shield#ProtectionGroupIdFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_shield.types.protection_group_id

ProtectionGroupIdFilters: TypeAlias = list[
    "capo_shield.types.protection_group_id.ProtectionGroupId"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ProtectionGroupIdFilters) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ProtectionGroupIdFilters) -> list:
    return list(value)
