"""Generated from Smithy shape ``com.amazonaws.route53resolver#FirewallRuleDomainSortBy``."""

from typing import Literal, TypeAlias

FirewallRuleDomainSortBy: TypeAlias = Literal[
    "TIME_ADDED",
    "DAILY_TOTAL",
    "TOTAL_REQUESTS",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FirewallRuleDomainSortBy) -> str:
    return value
