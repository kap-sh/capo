"""Generated from Smithy shape ``com.amazonaws.kiroadmin#TagList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kiro_admin.types.tag

TagList: TypeAlias = list["capo_kiro_admin.types.tag.Tag"]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: TagList) -> list:
    import capo_kiro_admin.types.tag

    out: list = []
    for item in value:
        out.append(capo_kiro_admin.types.tag.serialize_aws_json_1_0(item))
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: TagList) -> list:
    import capo_kiro_admin.types.tag

    out: list = []
    for item in value:
        out.append(capo_kiro_admin.types.tag.serialize_cbor(item))
    return out
