"""Generated from Smithy shape ``com.amazonaws.shield#Protections``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_shield.types.protection

Protections: TypeAlias = list["capo_shield.types.protection.Protection"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Protections:
    import capo_shield.types.protection

    out: Protections = []
    for item in data:
        if item is None:
            continue
        out.append(capo_shield.types.protection._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> Protections:
    import capo_shield.types.protection

    out: Protections = []
    for item in data:
        if item is None:
            continue
        out.append(capo_shield.types.protection._deserialize_cbor(item))
    return out
