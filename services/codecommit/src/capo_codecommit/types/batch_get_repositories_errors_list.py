"""Generated from Smithy shape ``com.amazonaws.codecommit#BatchGetRepositoriesErrorsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecommit.types.batch_get_repositories_error

BatchGetRepositoriesErrorsList: TypeAlias = list[
    "capo_codecommit.types.batch_get_repositories_error.BatchGetRepositoriesError"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BatchGetRepositoriesErrorsList:
    import capo_codecommit.types.batch_get_repositories_error

    out: BatchGetRepositoriesErrorsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codecommit.types.batch_get_repositories_error._deserialize_aws_json_1_1(
                item
            )
        )
    return out
