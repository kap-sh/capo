"""Generated from Smithy shape ``com.amazonaws.cloudhsmv2#TagKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudhsm_v2.types.tag_key

TagKeyList: TypeAlias = list["capo_cloudhsm_v2.types.tag_key.TagKey"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TagKeyList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TagKeyList) -> list:
    return list(value)
