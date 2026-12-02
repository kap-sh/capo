"""Generated from Smithy shape ``com.amazonaws.assurance#CommentSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.comment_summary

CommentSummaryList: TypeAlias = list[
    "capo_assurance.types.comment_summary.CommentSummary"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CommentSummaryList) -> list:
    import capo_assurance.types.comment_summary

    out: list = []
    for item in value:
        out.append(capo_assurance.types.comment_summary.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> CommentSummaryList:
    import capo_assurance.types.comment_summary

    out: CommentSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_assurance.types.comment_summary.deserialize_cbor(item))
    return out
