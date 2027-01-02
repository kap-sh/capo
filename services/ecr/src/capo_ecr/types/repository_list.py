"""Generated from Smithy shape ``com.amazonaws.ecr#RepositoryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr.types.repository

RepositoryList: TypeAlias = list["capo_ecr.types.repository.Repository"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RepositoryList:
    import capo_ecr.types.repository

    out: RepositoryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ecr.types.repository._deserialize_aws_json_1_1(item))
    return out
