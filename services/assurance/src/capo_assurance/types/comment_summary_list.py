"""Generated from Smithy shape ``com.amazonaws.assurance#CommentSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.comment_summary

CommentSummaryList: TypeAlias = list[
    "capo_assurance.types.comment_summary.CommentSummary"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> CommentSummaryList:
    import capo_assurance.types.comment_summary

    out: CommentSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_assurance.types.comment_summary._deserialize_cbor(item))
    return out
