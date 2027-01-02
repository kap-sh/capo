"""Generated from Smithy shape ``com.amazonaws.route53resolver#FirewallDomainStatusFilter``."""

from typing import Literal, TypeAlias

FirewallDomainStatusFilter: TypeAlias = Literal[
    "OBSERVED",
    "ALLOWED",
    "DENIED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FirewallDomainStatusFilter) -> str:
    return value
