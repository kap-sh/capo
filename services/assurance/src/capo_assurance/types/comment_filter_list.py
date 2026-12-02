"""Generated from Smithy shape ``com.amazonaws.assurance#CommentFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.comment_filter

CommentFilterList: TypeAlias = list["capo_assurance.types.comment_filter.CommentFilter"]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CommentFilterList) -> list:
    import capo_assurance.types.comment_filter

    out: list = []
    for item in value:
        out.append(capo_assurance.types.comment_filter.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> CommentFilterList:
    import capo_assurance.types.comment_filter

    out: CommentFilterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_assurance.types.comment_filter.deserialize_cbor(item))
    return out
