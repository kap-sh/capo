"""Generated from Smithy shape ``com.amazonaws.securityir#ListCommentsItem``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_security_ir.types.comment_body
    import capo_security_ir.types.comment_id
    import capo_security_ir.types.principal_id


class ListCommentsItem(TypedDict, closed=True):
    comment_id: "capo_security_ir.types.comment_id.CommentId"
    """<p/>"""
    created_date: NotRequired["datetime.datetime"]
    """<p/>"""
    last_updated_date: NotRequired["datetime.datetime"]
    """<p/>"""
    creator: NotRequired["capo_security_ir.types.principal_id.PrincipalId"]
    """<p/>"""
    last_updated_by: NotRequired["capo_security_ir.types.principal_id.PrincipalId"]
    """<p/>"""
    body: NotRequired["capo_security_ir.types.comment_body.CommentBody"]
    """<p/>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListCommentsItem:
    out: ListCommentsItem = {}  # type: ignore[typeddict-item]
    if data.get("commentId") is not None:
        out["comment_id"] = data["commentId"]
    else:
        out["comment_id"] = ""
    if data.get("createdDate") is not None:
        import capo_security_ir.types._prelude.timestamp

        out["created_date"] = (
            capo_security_ir.types._prelude.timestamp._deserialize_json(
                data["createdDate"]
            )
        )
    if data.get("lastUpdatedDate") is not None:
        import capo_security_ir.types._prelude.timestamp

        out["last_updated_date"] = (
            capo_security_ir.types._prelude.timestamp._deserialize_json(
                data["lastUpdatedDate"]
            )
        )
    if data.get("creator") is not None:
        out["creator"] = data["creator"]
    if data.get("lastUpdatedBy") is not None:
        out["last_updated_by"] = data["lastUpdatedBy"]
    if data.get("body") is not None:
        out["body"] = data["body"]
    return out


def _redact_sensitive(value: ListCommentsItem) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "body" in value:
        out["body"] = "*** Sensitive Data Redacted ***"
    return out
