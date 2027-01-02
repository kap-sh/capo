"""Generated from Smithy shape ``com.amazonaws.assurance#CommentList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.comment

CommentList: TypeAlias = list["capo_assurance.types.comment.Comment"]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> CommentList:
    import capo_assurance.types.comment

    out: CommentList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_assurance.types.comment._deserialize_cbor(item))
    return out


def _redact_sensitive(value: CommentList) -> list[Any]:
    import capo_assurance.types.comment

    return [capo_assurance.types.comment._redact_sensitive(item) for item in value]
