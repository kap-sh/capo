"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#VpcSecurityGroupMembership``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift_serverless.types.vpc_security_group_id


class VpcSecurityGroupMembership(TypedDict, closed=True):
    vpc_security_group_id: NotRequired[
        "capo_redshift_serverless.types.vpc_security_group_id.VpcSecurityGroupId"
    ]
    """<p>The unique identifier of the VPC security group.</p>"""
    status: NotRequired["str"]
    """<p>The status of the VPC security group.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> VpcSecurityGroupMembership:
    out: VpcSecurityGroupMembership = {}  # type: ignore[typeddict-item]
    if data.get("vpcSecurityGroupId") is not None:
        out["vpc_security_group_id"] = data["vpcSecurityGroupId"]
    if data.get("status") is not None:
        out["status"] = data["status"]
    return out
