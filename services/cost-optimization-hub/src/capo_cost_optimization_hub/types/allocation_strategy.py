"""Generated from Smithy shape ``com.amazonaws.costoptimizationhub#AllocationStrategy``."""

from typing import Literal, TypeAlias, cast

AllocationStrategy: TypeAlias = Literal[
    "Prioritized",
    "LowestPrice",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> AllocationStrategy:
    return cast(AllocationStrategy, data)
