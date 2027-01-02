"""Generated from Smithy shape ``com.amazonaws.codecommit#RepositoryNameIdPairList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecommit.types.repository_name_id_pair

RepositoryNameIdPairList: TypeAlias = list[
    "capo_codecommit.types.repository_name_id_pair.RepositoryNameIdPair"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RepositoryNameIdPairList:
    import capo_codecommit.types.repository_name_id_pair

    out: RepositoryNameIdPairList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codecommit.types.repository_name_id_pair._deserialize_aws_json_1_1(
                item
            )
        )
    return out
