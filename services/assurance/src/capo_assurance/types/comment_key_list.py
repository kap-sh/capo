"""Generated from Smithy shape ``com.amazonaws.assurance#CommentKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.comment_key

CommentKeyList: TypeAlias = list["capo_assurance.types.comment_key.CommentKey"]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CommentKeyList) -> list:
    import capo_assurance.types.comment_key

    out: list = []
    for item in value:
        out.append(capo_assurance.types.comment_key.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> CommentKeyList:
    import capo_assurance.types.comment_key

    out: CommentKeyList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_assurance.types.comment_key.deserialize_cbor(item))
    return out
