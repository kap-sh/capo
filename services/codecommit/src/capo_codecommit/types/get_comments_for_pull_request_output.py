"""Generated from Smithy shape ``com.amazonaws.codecommit#GetCommentsForPullRequestOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.comments_for_pull_request_data
    import capo_codecommit.types.next_token


class GetCommentsForPullRequestOutput(TypedDict, closed=True):
    comments_for_pull_request_data: NotRequired[
        "capo_codecommit.types.comments_for_pull_request_data.CommentsForPullRequestData"
    ]
    """<p>An array of comment objects on the pull request.</p>"""
    next_token: NotRequired["capo_codecommit.types.next_token.NextToken"]
    """<p>An enumeration token that can be used in a request to return the next batch of the results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetCommentsForPullRequestOutput:
    out: GetCommentsForPullRequestOutput = {}  # type: ignore[typeddict-item]
    if data.get("commentsForPullRequestData") is not None:
        import capo_codecommit.types.comments_for_pull_request_data

        out["comments_for_pull_request_data"] = (
            capo_codecommit.types.comments_for_pull_request_data._deserialize_aws_json_1_1(
                data["commentsForPullRequestData"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
