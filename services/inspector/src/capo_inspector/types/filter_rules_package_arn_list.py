"""Generated from Smithy shape ``com.amazonaws.inspector#FilterRulesPackageArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector.types.arn

FilterRulesPackageArnList: TypeAlias = list["capo_inspector.types.arn.Arn"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FilterRulesPackageArnList) -> list:
    return list(value)
