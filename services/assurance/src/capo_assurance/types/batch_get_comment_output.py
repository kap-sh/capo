"""Generated from Smithy shape ``com.amazonaws.assurance#BatchGetCommentOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.batch_get_comment_error_list
    import capo_assurance.types.comment_list


class BatchGetCommentOutput(TypedDict, closed=True):
    comments: "capo_assurance.types.comment_list.CommentList"
    """<p>The list of comments.</p>"""
    errors: "capo_assurance.types.batch_get_comment_error_list.BatchGetCommentErrorList"
    """<p>The entries for requested comments that the operation could not return. Empty when the operation returned all of them; a request in which every comment failed still succeeds.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: BatchGetCommentOutput) -> dict:
    out: dict = {}
    import capo_assurance.types.comment_list

    out["comments"] = capo_assurance.types.comment_list.serialize_cbor(
        value["comments"]
    )
    import capo_assurance.types.batch_get_comment_error_list

    out["errors"] = capo_assurance.types.batch_get_comment_error_list.serialize_cbor(
        value["errors"]
    )
    return out


def deserialize_cbor(data: dict) -> BatchGetCommentOutput:
    out: BatchGetCommentOutput = {}  # type: ignore[typeddict-item]
    if data.get("comments") is not None:
        import capo_assurance.types.comment_list

        out["comments"] = capo_assurance.types.comment_list.deserialize_cbor(
            data["comments"]
        )
    else:
        out["comments"] = []
    if data.get("errors") is not None:
        import capo_assurance.types.batch_get_comment_error_list

        out["errors"] = (
            capo_assurance.types.batch_get_comment_error_list.deserialize_cbor(
                data["errors"]
            )
        )
    else:
        out["errors"] = []
    return out


def redact_sensitive(value: BatchGetCommentOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "comments" in value:
        import capo_assurance.types.comment_list

        out["comments"] = capo_assurance.types.comment_list.redact_sensitive(
            value["comments"]
        )
    return out
