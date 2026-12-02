"""Generated from Smithy shape ``com.amazonaws.route53resolver#FirewallRuleDomainSortOrder``."""

from typing import Literal, TypeAlias, cast

FirewallRuleDomainSortOrder: TypeAlias = Literal[
    "ASC",
    "DESC",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: FirewallRuleDomainSortOrder) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> FirewallRuleDomainSortOrder:
    return cast(FirewallRuleDomainSortOrder, data)
