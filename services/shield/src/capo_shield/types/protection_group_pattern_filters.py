"""Generated from Smithy shape ``com.amazonaws.shield#ProtectionGroupPatternFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_shield.types.protection_group_pattern

ProtectionGroupPatternFilters: TypeAlias = list[
    "capo_shield.types.protection_group_pattern.ProtectionGroupPattern"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ProtectionGroupPatternFilters) -> list:
    import capo_shield.types.protection_group_pattern

    out: list = []
    for item in value:
        out.append(
            capo_shield.types.protection_group_pattern._serialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ProtectionGroupPatternFilters) -> list:
    import capo_shield.types.protection_group_pattern

    out: list = []
    for item in value:
        out.append(capo_shield.types.protection_group_pattern._serialize_cbor(item))
    return out
