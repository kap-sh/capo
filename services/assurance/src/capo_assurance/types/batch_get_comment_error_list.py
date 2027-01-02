"""Generated from Smithy shape ``com.amazonaws.assurance#BatchGetCommentErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.batch_get_comment_error

BatchGetCommentErrorList: TypeAlias = list[
    "capo_assurance.types.batch_get_comment_error.BatchGetCommentError"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> BatchGetCommentErrorList:
    import capo_assurance.types.batch_get_comment_error

    out: BatchGetCommentErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_assurance.types.batch_get_comment_error._deserialize_cbor(item))
    return out
