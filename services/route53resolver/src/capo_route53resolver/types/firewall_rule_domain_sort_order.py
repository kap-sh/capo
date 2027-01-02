"""Generated from Smithy shape ``com.amazonaws.route53resolver#FirewallRuleDomainSortOrder``."""

from typing import Literal, TypeAlias

FirewallRuleDomainSortOrder: TypeAlias = Literal[
    "ASC",
    "DESC",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FirewallRuleDomainSortOrder) -> str:
    return value
