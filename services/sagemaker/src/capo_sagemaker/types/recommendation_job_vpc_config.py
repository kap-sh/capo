"""Generated from Smithy shape ``com.amazonaws.sagemaker#RecommendationJobVpcConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.recommendation_job_vpc_security_group_ids
    import capo_sagemaker.types.recommendation_job_vpc_subnets


class RecommendationJobVpcConfig(TypedDict, closed=True):
    security_group_ids: NotRequired[
        "capo_sagemaker.types.recommendation_job_vpc_security_group_ids.RecommendationJobVpcSecurityGroupIds"
    ]
    """<p>The VPC security group IDs. IDs have the form of <code>sg-xxxxxxxx</code>. Specify the security groups for the VPC that is specified in the <code>Subnets</code> field.</p>"""
    subnets: NotRequired[
        "capo_sagemaker.types.recommendation_job_vpc_subnets.RecommendationJobVpcSubnets"
    ]
    """<p>The ID of the subnets in the VPC to which you want to connect your model.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RecommendationJobVpcConfig) -> dict:
    out: dict = {}
    if "security_group_ids" in value:
        import capo_sagemaker.types.recommendation_job_vpc_security_group_ids

        out["SecurityGroupIds"] = (
            capo_sagemaker.types.recommendation_job_vpc_security_group_ids._serialize_aws_json_1_1(
                value["security_group_ids"]
            )
        )
    if "subnets" in value:
        import capo_sagemaker.types.recommendation_job_vpc_subnets

        out["Subnets"] = (
            capo_sagemaker.types.recommendation_job_vpc_subnets._serialize_aws_json_1_1(
                value["subnets"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> RecommendationJobVpcConfig:
    out: RecommendationJobVpcConfig = {}  # type: ignore[typeddict-item]
    if data.get("SecurityGroupIds") is not None:
        import capo_sagemaker.types.recommendation_job_vpc_security_group_ids

        out["security_group_ids"] = (
            capo_sagemaker.types.recommendation_job_vpc_security_group_ids._deserialize_aws_json_1_1(
                data["SecurityGroupIds"]
            )
        )
    if data.get("Subnets") is not None:
        import capo_sagemaker.types.recommendation_job_vpc_subnets

        out["subnets"] = (
            capo_sagemaker.types.recommendation_job_vpc_subnets._deserialize_aws_json_1_1(
                data["Subnets"]
            )
        )
    return out
