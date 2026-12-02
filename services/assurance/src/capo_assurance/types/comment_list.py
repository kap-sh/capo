"""Generated from Smithy shape ``com.amazonaws.assurance#CommentList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.comment

CommentList: TypeAlias = list["capo_assurance.types.comment.Comment"]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CommentList) -> list:
    import capo_assurance.types.comment

    out: list = []
    for item in value:
        out.append(capo_assurance.types.comment.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> CommentList:
    import capo_assurance.types.comment

    out: CommentList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_assurance.types.comment.deserialize_cbor(item))
    return out


def redact_sensitive(value: CommentList) -> list[Any]:
    import capo_assurance.types.comment

    return [capo_assurance.types.comment.redact_sensitive(item) for item in value]
