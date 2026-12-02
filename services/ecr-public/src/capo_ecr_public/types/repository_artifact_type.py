"""Generated from Smithy shape ``com.amazonaws.ecrpublic#RepositoryArtifactType``."""

from typing import Literal, TypeAlias, cast

RepositoryArtifactType: TypeAlias = Literal[
    "IMAGE",
    "HELM",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: RepositoryArtifactType) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> RepositoryArtifactType:
    return cast(RepositoryArtifactType, data)
