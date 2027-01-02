"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsRedshiftClusterVpcSecurityGroup``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AwsRedshiftClusterVpcSecurityGroup(TypedDict, closed=True):
    status: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The status of the VPC security group.</p>"""
    vpc_security_group_id: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The identifier of the VPC security group.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsRedshiftClusterVpcSecurityGroup) -> dict:
    out: dict = {}
    if "status" in value:
        out["Status"] = value["status"]
    if "vpc_security_group_id" in value:
        out["VpcSecurityGroupId"] = value["vpc_security_group_id"]
    return out


def _deserialize_json(data: dict) -> AwsRedshiftClusterVpcSecurityGroup:
    out: AwsRedshiftClusterVpcSecurityGroup = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    if data.get("VpcSecurityGroupId") is not None:
        out["vpc_security_group_id"] = data["VpcSecurityGroupId"]
    return out
