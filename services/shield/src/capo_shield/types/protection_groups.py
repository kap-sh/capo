"""Generated from Smithy shape ``com.amazonaws.shield#ProtectionGroups``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_shield.types.protection_group

ProtectionGroups: TypeAlias = list["capo_shield.types.protection_group.ProtectionGroup"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ProtectionGroups:
    import capo_shield.types.protection_group

    out: ProtectionGroups = []
    for item in data:
        if item is None:
            continue
        out.append(capo_shield.types.protection_group._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ProtectionGroups:
    import capo_shield.types.protection_group

    out: ProtectionGroups = []
    for item in data:
        if item is None:
            continue
        out.append(capo_shield.types.protection_group._deserialize_cbor(item))
    return out
