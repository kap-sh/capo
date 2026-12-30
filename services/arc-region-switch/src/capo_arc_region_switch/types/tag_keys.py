"""Generated from Smithy shape ``com.amazonaws.arcregionswitch#TagKeys``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_arc_region_switch.types.tag_key

TagKeys: TypeAlias = list["capo_arc_region_switch.types.tag_key.TagKey"]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: TagKeys) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: TagKeys) -> list:
    return list(value)
