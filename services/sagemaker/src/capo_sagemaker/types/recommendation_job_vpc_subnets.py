"""Generated from Smithy shape ``com.amazonaws.sagemaker#RecommendationJobVpcSubnets``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.recommendation_job_vpc_subnet_id

RecommendationJobVpcSubnets: TypeAlias = list[
    "capo_sagemaker.types.recommendation_job_vpc_subnet_id.RecommendationJobVpcSubnetId"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RecommendationJobVpcSubnets) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> RecommendationJobVpcSubnets:
    return [item for item in data if item is not None]
