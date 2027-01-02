"""Generated from Smithy shape ``com.amazonaws.route53resolver#FirewallDomainUpdateOperation``."""

from typing import Literal, TypeAlias

FirewallDomainUpdateOperation: TypeAlias = Literal[
    "ADD",
    "REMOVE",
    "REPLACE",
    "DENY",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: FirewallDomainUpdateOperation) -> str:
    return value
