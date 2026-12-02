"""Generated from Smithy shape ``com.amazonaws.assurance#BatchGetCommentErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.batch_get_comment_error

BatchGetCommentErrorList: TypeAlias = list[
    "capo_assurance.types.batch_get_comment_error.BatchGetCommentError"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: BatchGetCommentErrorList) -> list:
    import capo_assurance.types.batch_get_comment_error

    out: list = []
    for item in value:
        out.append(capo_assurance.types.batch_get_comment_error.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> BatchGetCommentErrorList:
    import capo_assurance.types.batch_get_comment_error

    out: BatchGetCommentErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_assurance.types.batch_get_comment_error.deserialize_cbor(item))
    return out
