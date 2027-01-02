"""Generated from Smithy shape ``com.amazonaws.shield#Limits``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_shield.types.limit

Limits: TypeAlias = list["capo_shield.types.limit.Limit"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Limits:
    import capo_shield.types.limit

    out: Limits = []
    for item in data:
        if item is None:
            continue
        out.append(capo_shield.types.limit._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> Limits:
    import capo_shield.types.limit

    out: Limits = []
    for item in data:
        if item is None:
            continue
        out.append(capo_shield.types.limit._deserialize_cbor(item))
    return out
