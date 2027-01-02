"""Generated from Smithy shape ``com.amazonaws.sagemaker#WorkforceVpcConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.workforce_security_group_ids
    import capo_sagemaker.types.workforce_subnets
    import capo_sagemaker.types.workforce_vpc_id


class WorkforceVpcConfigRequest(TypedDict, closed=True):
    vpc_id: NotRequired["capo_sagemaker.types.workforce_vpc_id.WorkforceVpcId"]
    """<p>The ID of the VPC that the workforce uses for communication.</p>"""
    security_group_ids: NotRequired[
        "capo_sagemaker.types.workforce_security_group_ids.WorkforceSecurityGroupIds"
    ]
    """<p>The VPC security group IDs, in the form <code>sg-xxxxxxxx</code>. The security groups must be for the same VPC as specified in the subnet.</p>"""
    subnets: NotRequired["capo_sagemaker.types.workforce_subnets.WorkforceSubnets"]
    """<p>The ID of the subnets in the VPC that you want to connect.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: WorkforceVpcConfigRequest) -> dict:
    out: dict = {}
    if "vpc_id" in value:
        out["VpcId"] = value["vpc_id"]
    if "security_group_ids" in value:
        import capo_sagemaker.types.workforce_security_group_ids

        out["SecurityGroupIds"] = (
            capo_sagemaker.types.workforce_security_group_ids._serialize_aws_json_1_1(
                value["security_group_ids"]
            )
        )
    if "subnets" in value:
        import capo_sagemaker.types.workforce_subnets

        out["Subnets"] = capo_sagemaker.types.workforce_subnets._serialize_aws_json_1_1(
            value["subnets"]
        )
    return out
