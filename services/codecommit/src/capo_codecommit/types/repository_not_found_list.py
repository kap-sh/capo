"""Generated from Smithy shape ``com.amazonaws.codecommit#RepositoryNotFoundList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecommit.types.repository_name

RepositoryNotFoundList: TypeAlias = list[
    "capo_codecommit.types.repository_name.RepositoryName"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RepositoryNotFoundList:
    return [item for item in data if item is not None]
