"""Generated from Smithy shape ``com.amazonaws.inspector#BatchDescribeArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector.types.arn

BatchDescribeArnList: TypeAlias = list["capo_inspector.types.arn.Arn"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BatchDescribeArnList) -> list:
    return list(value)
