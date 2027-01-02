"""Generated from Smithy shape ``com.amazonaws.assurance#CommentFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.comment_filter

CommentFilterList: TypeAlias = list["capo_assurance.types.comment_filter.CommentFilter"]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CommentFilterList) -> list:
    import capo_assurance.types.comment_filter

    out: list = []
    for item in value:
        out.append(capo_assurance.types.comment_filter._serialize_cbor(item))
    return out
