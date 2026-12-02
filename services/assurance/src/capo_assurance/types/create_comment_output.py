"""Generated from Smithy shape ``com.amazonaws.assurance#CreateCommentOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.comment_id


class CreateCommentOutput(TypedDict, closed=True):
    comment_id: "capo_assurance.types.comment_id.CommentId"
    """<p>The unique identifier of the comment.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CreateCommentOutput) -> dict:
    out: dict = {}
    out["commentId"] = value["comment_id"]
    return out


def deserialize_cbor(data: dict) -> CreateCommentOutput:
    out: CreateCommentOutput = {}  # type: ignore[typeddict-item]
    if data.get("commentId") is not None:
        out["comment_id"] = data["commentId"]
    else:
        out["comment_id"] = ""
    return out
