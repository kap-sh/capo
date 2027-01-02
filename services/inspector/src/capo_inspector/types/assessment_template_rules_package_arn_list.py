"""Generated from Smithy shape ``com.amazonaws.inspector#AssessmentTemplateRulesPackageArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector.types.arn

AssessmentTemplateRulesPackageArnList: TypeAlias = list["capo_inspector.types.arn.Arn"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AssessmentTemplateRulesPackageArnList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> AssessmentTemplateRulesPackageArnList:
    return [item for item in data if item is not None]
