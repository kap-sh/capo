"""Generated from Smithy shape ``com.amazonaws.codecommit#RepositoryNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecommit.types.repository_name

RepositoryNameList: TypeAlias = list[
    "capo_codecommit.types.repository_name.RepositoryName"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RepositoryNameList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> RepositoryNameList:
    return [item for item in data if item is not None]
