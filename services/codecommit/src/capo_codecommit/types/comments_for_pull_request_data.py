"""Generated from Smithy shape ``com.amazonaws.codecommit#CommentsForPullRequestData``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecommit.types.comments_for_pull_request

CommentsForPullRequestData: TypeAlias = list[
    "capo_codecommit.types.comments_for_pull_request.CommentsForPullRequest"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CommentsForPullRequestData:
    import capo_codecommit.types.comments_for_pull_request

    out: CommentsForPullRequestData = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codecommit.types.comments_for_pull_request._deserialize_aws_json_1_1(
                item
            )
        )
    return out
