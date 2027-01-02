"""Generated from Smithy shape ``com.amazonaws.directoryservice#TagKeys``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_directory_service.types.tag_key

TagKeys: TypeAlias = list["capo_directory_service.types.tag_key.TagKey"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TagKeys) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TagKeys) -> list:
    return list(value)
