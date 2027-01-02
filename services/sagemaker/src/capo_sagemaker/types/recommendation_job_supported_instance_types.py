"""Generated from Smithy shape ``com.amazonaws.sagemaker#RecommendationJobSupportedInstanceTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.string

RecommendationJobSupportedInstanceTypes: TypeAlias = list[
    "capo_sagemaker.types.string.String"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RecommendationJobSupportedInstanceTypes) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> RecommendationJobSupportedInstanceTypes:
    return [item for item in data if item is not None]
