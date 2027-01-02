"""Generated from Smithy shape ``com.amazonaws.codecommit#BatchGetCommitsErrorsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecommit.types.batch_get_commits_error

BatchGetCommitsErrorsList: TypeAlias = list[
    "capo_codecommit.types.batch_get_commits_error.BatchGetCommitsError"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BatchGetCommitsErrorsList:
    import capo_codecommit.types.batch_get_commits_error

    out: BatchGetCommitsErrorsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codecommit.types.batch_get_commits_error._deserialize_aws_json_1_1(
                item
            )
        )
    return out
