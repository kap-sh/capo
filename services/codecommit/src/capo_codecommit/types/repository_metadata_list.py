"""Generated from Smithy shape ``com.amazonaws.codecommit#RepositoryMetadataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecommit.types.repository_metadata

RepositoryMetadataList: TypeAlias = list[
    "capo_codecommit.types.repository_metadata.RepositoryMetadata"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RepositoryMetadataList:
    import capo_codecommit.types.repository_metadata

    out: RepositoryMetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codecommit.types.repository_metadata._deserialize_aws_json_1_1(item)
        )
    return out
