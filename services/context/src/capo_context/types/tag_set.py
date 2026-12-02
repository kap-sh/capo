"""Generated from Smithy shape ``com.amazonaws.context#TagSet``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.tag_string

TagSet: TypeAlias = list["capo_context.types.tag_string.TagString"]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: TagSet) -> list:
    return list(value)


def deserialize_cbor(data: list) -> TagSet:
    return [item for item in data if item is not None]
