"""Generated from Smithy shape ``com.amazonaws.ecr#PullTimeUpdateExclusionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr.types.principal_arn

PullTimeUpdateExclusionList: TypeAlias = list[
    "capo_ecr.types.principal_arn.PrincipalArn"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PullTimeUpdateExclusionList:
    return [item for item in data if item is not None]
