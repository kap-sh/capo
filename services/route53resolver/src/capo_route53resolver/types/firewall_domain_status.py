"""Generated from Smithy shape ``com.amazonaws.route53resolver#FirewallDomainStatus``."""

from typing import Literal, TypeAlias, cast

FirewallDomainStatus: TypeAlias = Literal[
    "OBSERVED",
    "ALLOWED",
    "DENIED",
    "UNKNOWN",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: FirewallDomainStatus) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> FirewallDomainStatus:
    return cast(FirewallDomainStatus, data)
