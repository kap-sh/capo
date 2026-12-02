"""Generated from Smithy shape ``com.amazonaws.ecrpublic#RepositoryArtifactTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr_public.types.repository_artifact_type

RepositoryArtifactTypeList: TypeAlias = list[
    "capo_ecr_public.types.repository_artifact_type.RepositoryArtifactType"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: RepositoryArtifactTypeList) -> list:
    import capo_ecr_public.types.repository_artifact_type

    out: list = []
    for item in value:
        out.append(
            capo_ecr_public.types.repository_artifact_type.serialize_aws_json_1_1(item)
        )
    return out


def deserialize_aws_json_1_1(data: list) -> RepositoryArtifactTypeList:
    import capo_ecr_public.types.repository_artifact_type

    out: RepositoryArtifactTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ecr_public.types.repository_artifact_type.deserialize_aws_json_1_1(
                item
            )
        )
    return out
