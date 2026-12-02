"""Generated from Smithy shape ``com.amazonaws.acm#ProvisioningStatus``."""

from typing import Literal, TypeAlias, cast

"""How far setup of a feature has progressed across the organization's accounts. Values can be added; clients must accept values they do not know."""
ProvisioningStatus: TypeAlias = Literal[
    "ENABLING",
    "ENABLED",
    "DISABLING",
    "DISABLED",
    "FAILED",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ProvisioningStatus) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> ProvisioningStatus:
    return cast(ProvisioningStatus, data)
