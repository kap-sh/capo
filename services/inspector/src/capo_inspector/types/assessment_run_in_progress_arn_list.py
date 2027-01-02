"""Generated from Smithy shape ``com.amazonaws.inspector#AssessmentRunInProgressArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector.types.arn

AssessmentRunInProgressArnList: TypeAlias = list["capo_inspector.types.arn.Arn"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AssessmentRunInProgressArnList:
    return [item for item in data if item is not None]
