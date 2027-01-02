"""Generated from Smithy shape ``com.amazonaws.ecr#ArtifactStatus``."""

from typing import Literal, TypeAlias, cast

ArtifactStatus: TypeAlias = Literal[
    "ACTIVE",
    "ARCHIVED",
    "ACTIVATING",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> ArtifactStatus:
    return cast(ArtifactStatus, data)
