"""Generated from Smithy shape ``com.amazonaws.ssm#PatchDeploymentStatus``."""

from typing import Literal, TypeAlias, cast

PatchDeploymentStatus: TypeAlias = Literal[
    "APPROVED",
    "PENDING_APPROVAL",
    "EXPLICIT_APPROVED",
    "EXPLICIT_REJECTED",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> PatchDeploymentStatus:
    return cast(PatchDeploymentStatus, data)
