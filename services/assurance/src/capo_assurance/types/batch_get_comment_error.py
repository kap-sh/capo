"""Generated from Smithy shape ``com.amazonaws.assurance#BatchGetCommentError``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_assurance.errors import DeserializationError

if TYPE_CHECKING:
    import capo_assurance.types.comment_key


class BatchGetCommentError(TypedDict, closed=True):
    key: "capo_assurance.types.comment_key.CommentKey"
    """<p>The identifier of the comment that the operation could not retrieve.</p>"""
    code: "str"
    """<p>The error code. Known values: NOT_FOUND, ACCESS_DENIED, THROTTLED, INTERNAL_ERROR.</p>"""
    message: "str"
    """<p>A human-readable explanation of why the operation could not return this comment. Intended for display and logging; match on <code>code</code> for programmatic handling.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: BatchGetCommentError) -> dict:
    out: dict = {}
    import capo_assurance.types.comment_key

    out["key"] = capo_assurance.types.comment_key.serialize_cbor(value["key"])
    out["code"] = value["code"]
    out["message"] = value["message"]
    return out


def deserialize_cbor(data: dict) -> BatchGetCommentError:
    out: BatchGetCommentError = {}  # type: ignore[typeddict-item]
    if data.get("key") is not None:
        import capo_assurance.types.comment_key

        out["key"] = capo_assurance.types.comment_key.deserialize_cbor(data["key"])
    else:
        raise DeserializationError("BatchGetCommentError.key required")
    if data.get("code") is not None:
        out["code"] = data["code"]
    else:
        out["code"] = ""
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    return out
