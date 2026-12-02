"""Generated from Smithy shape ``com.amazonaws.route53resolver#FirewallDomainStatusFilter``."""

from typing import Literal, TypeAlias, cast

FirewallDomainStatusFilter: TypeAlias = Literal[
    "OBSERVED",
    "ALLOWED",
    "DENIED",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: FirewallDomainStatusFilter) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> FirewallDomainStatusFilter:
    return cast(FirewallDomainStatusFilter, data)
