"""Generated from Smithy shape ``com.amazonaws.codecommit#GetCommentsForComparedCommitOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.comments_for_compared_commit_data
    import capo_codecommit.types.next_token


class GetCommentsForComparedCommitOutput(TypedDict, closed=True):
    comments_for_compared_commit_data: NotRequired[
        "capo_codecommit.types.comments_for_compared_commit_data.CommentsForComparedCommitData"
    ]
    """<p>A list of comment objects on the compared commit.</p>"""
    next_token: NotRequired["capo_codecommit.types.next_token.NextToken"]
    """<p>An enumeration token that can be used in a request to return the next batch of the results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetCommentsForComparedCommitOutput:
    out: GetCommentsForComparedCommitOutput = {}  # type: ignore[typeddict-item]
    if data.get("commentsForComparedCommitData") is not None:
        import capo_codecommit.types.comments_for_compared_commit_data

        out["comments_for_compared_commit_data"] = (
            capo_codecommit.types.comments_for_compared_commit_data._deserialize_aws_json_1_1(
                data["commentsForComparedCommitData"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
