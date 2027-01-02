"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsRdsDbSecurityGroupIpRanges``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.aws_rds_db_security_group_ip_range

AwsRdsDbSecurityGroupIpRanges: TypeAlias = list[
    "capo_securityhub.types.aws_rds_db_security_group_ip_range.AwsRdsDbSecurityGroupIpRange"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsRdsDbSecurityGroupIpRanges) -> list:
    import capo_securityhub.types.aws_rds_db_security_group_ip_range

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.aws_rds_db_security_group_ip_range._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> AwsRdsDbSecurityGroupIpRanges:
    import capo_securityhub.types.aws_rds_db_security_group_ip_range

    out: AwsRdsDbSecurityGroupIpRanges = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.aws_rds_db_security_group_ip_range._deserialize_json(
                item
            )
        )
    return out
