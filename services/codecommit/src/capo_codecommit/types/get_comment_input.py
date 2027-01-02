"""Generated from Smithy shape ``com.amazonaws.codecommit#GetCommentInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.comment_id


class GetCommentInput(TypedDict, closed=True):
    comment_id: "capo_codecommit.types.comment_id.CommentId"
    """<p>The unique, system-generated ID of the comment. To get this ID, use <a>GetCommentsForComparedCommit</a> or <a>GetCommentsForPullRequest</a>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetCommentInput) -> dict:
    out: dict = {}
    out["commentId"] = value["comment_id"]
    return out
