"""Generated from Smithy shape ``com.amazonaws.inspector#AssessmentRulesPackageArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector.types.arn

AssessmentRulesPackageArnList: TypeAlias = list["capo_inspector.types.arn.Arn"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AssessmentRulesPackageArnList:
    return [item for item in data if item is not None]
