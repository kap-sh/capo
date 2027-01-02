"""Generated from Smithy shape ``com.amazonaws.codecommit#CommentsForComparedCommitData``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecommit.types.comments_for_compared_commit

CommentsForComparedCommitData: TypeAlias = list[
    "capo_codecommit.types.comments_for_compared_commit.CommentsForComparedCommit"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CommentsForComparedCommitData:
    import capo_codecommit.types.comments_for_compared_commit

    out: CommentsForComparedCommitData = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codecommit.types.comments_for_compared_commit._deserialize_aws_json_1_1(
                item
            )
        )
    return out
