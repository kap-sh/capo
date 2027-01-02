"""Generated from Smithy shape ``com.amazonaws.sagemaker#OptimizationTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.optimization_type

OptimizationTypes: TypeAlias = list[
    "capo_sagemaker.types.optimization_type.OptimizationType"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> OptimizationTypes:
    return [item for item in data if item is not None]
