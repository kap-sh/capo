"""Generated from Smithy shape ``com.amazonaws.codestarconnections#PublishDeploymentStatus``."""

from typing import Literal, TypeAlias, cast

PublishDeploymentStatus: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: PublishDeploymentStatus) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> PublishDeploymentStatus:
    return cast(PublishDeploymentStatus, data)
