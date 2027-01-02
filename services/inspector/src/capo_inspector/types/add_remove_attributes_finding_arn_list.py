"""Generated from Smithy shape ``com.amazonaws.inspector#AddRemoveAttributesFindingArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector.types.arn

AddRemoveAttributesFindingArnList: TypeAlias = list["capo_inspector.types.arn.Arn"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AddRemoveAttributesFindingArnList) -> list:
    return list(value)
