"""Generated from Smithy shape ``com.amazonaws.elbproxy#TagKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elb_proxy.types.tag_key

TagKeyList: TypeAlias = list["capo_elb_proxy.types.tag_key.TagKey"]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: TagKeyList) -> list:
    return list(value)


def deserialize_cbor(data: list) -> TagKeyList:
    return [item for item in data if item is not None]
