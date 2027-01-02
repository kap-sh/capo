"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsRdsDbSecurityGroupDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.aws_rds_db_security_group_ec2_security_groups
    import capo_securityhub.types.aws_rds_db_security_group_ip_ranges
    import capo_securityhub.types.non_empty_string


class AwsRdsDbSecurityGroupDetails(TypedDict, closed=True):
    db_security_group_arn: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The ARN for the DB security group.</p>"""
    db_security_group_description: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>Provides the description of the DB security group.</p>"""
    db_security_group_name: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>Specifies the name of the DB security group.</p>"""
    ec2_security_groups: NotRequired[
        "capo_securityhub.types.aws_rds_db_security_group_ec2_security_groups.AwsRdsDbSecurityGroupEc2SecurityGroups"
    ]
    """<p>Contains a list of EC2 security groups.</p>"""
    ip_ranges: NotRequired[
        "capo_securityhub.types.aws_rds_db_security_group_ip_ranges.AwsRdsDbSecurityGroupIpRanges"
    ]
    """<p>Contains a list of IP ranges.</p>"""
    owner_id: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>Provides the Amazon Web Services ID of the owner of a specific DB security group.</p>"""
    vpc_id: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>Provides VPC ID associated with the DB security group. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsRdsDbSecurityGroupDetails) -> dict:
    out: dict = {}
    if "db_security_group_arn" in value:
        out["DbSecurityGroupArn"] = value["db_security_group_arn"]
    if "db_security_group_description" in value:
        out["DbSecurityGroupDescription"] = value["db_security_group_description"]
    if "db_security_group_name" in value:
        out["DbSecurityGroupName"] = value["db_security_group_name"]
    if "ec2_security_groups" in value:
        import capo_securityhub.types.aws_rds_db_security_group_ec2_security_groups

        out["Ec2SecurityGroups"] = (
            capo_securityhub.types.aws_rds_db_security_group_ec2_security_groups._serialize_json(
                value["ec2_security_groups"]
            )
        )
    if "ip_ranges" in value:
        import capo_securityhub.types.aws_rds_db_security_group_ip_ranges

        out["IpRanges"] = (
            capo_securityhub.types.aws_rds_db_security_group_ip_ranges._serialize_json(
                value["ip_ranges"]
            )
        )
    if "owner_id" in value:
        out["OwnerId"] = value["owner_id"]
    if "vpc_id" in value:
        out["VpcId"] = value["vpc_id"]
    return out


def _deserialize_json(data: dict) -> AwsRdsDbSecurityGroupDetails:
    out: AwsRdsDbSecurityGroupDetails = {}  # type: ignore[typeddict-item]
    if data.get("DbSecurityGroupArn") is not None:
        out["db_security_group_arn"] = data["DbSecurityGroupArn"]
    if data.get("DbSecurityGroupDescription") is not None:
        out["db_security_group_description"] = data["DbSecurityGroupDescription"]
    if data.get("DbSecurityGroupName") is not None:
        out["db_security_group_name"] = data["DbSecurityGroupName"]
    if data.get("Ec2SecurityGroups") is not None:
        import capo_securityhub.types.aws_rds_db_security_group_ec2_security_groups

        out["ec2_security_groups"] = (
            capo_securityhub.types.aws_rds_db_security_group_ec2_security_groups._deserialize_json(
                data["Ec2SecurityGroups"]
            )
        )
    if data.get("IpRanges") is not None:
        import capo_securityhub.types.aws_rds_db_security_group_ip_ranges

        out["ip_ranges"] = (
            capo_securityhub.types.aws_rds_db_security_group_ip_ranges._deserialize_json(
                data["IpRanges"]
            )
        )
    if data.get("OwnerId") is not None:
        out["owner_id"] = data["OwnerId"]
    if data.get("VpcId") is not None:
        out["vpc_id"] = data["VpcId"]
    return out
