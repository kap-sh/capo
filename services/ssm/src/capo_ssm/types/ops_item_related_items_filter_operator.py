"""Generated from Smithy shape ``com.amazonaws.ssm#OpsItemRelatedItemsFilterOperator``."""

from typing import Literal, TypeAlias

OpsItemRelatedItemsFilterOperator: TypeAlias = Literal["Equal",]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OpsItemRelatedItemsFilterOperator) -> str:
    return value
