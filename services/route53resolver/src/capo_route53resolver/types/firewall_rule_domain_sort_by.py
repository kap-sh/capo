"""Generated from Smithy shape ``com.amazonaws.route53resolver#FirewallRuleDomainSortBy``."""

from typing import Literal, TypeAlias, cast

FirewallRuleDomainSortBy: TypeAlias = Literal[
    "TIME_ADDED",
    "DAILY_TOTAL",
    "TOTAL_REQUESTS",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: FirewallRuleDomainSortBy) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> FirewallRuleDomainSortBy:
    return cast(FirewallRuleDomainSortBy, data)
