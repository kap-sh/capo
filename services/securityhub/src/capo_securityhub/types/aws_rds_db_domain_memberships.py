"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsRdsDbDomainMemberships``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.aws_rds_db_domain_membership

AwsRdsDbDomainMemberships: TypeAlias = list[
    "capo_securityhub.types.aws_rds_db_domain_membership.AwsRdsDbDomainMembership"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsRdsDbDomainMemberships) -> list:
    import capo_securityhub.types.aws_rds_db_domain_membership

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.aws_rds_db_domain_membership._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> AwsRdsDbDomainMemberships:
    import capo_securityhub.types.aws_rds_db_domain_membership

    out: AwsRdsDbDomainMemberships = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.aws_rds_db_domain_membership._deserialize_json(item)
        )
    return out
