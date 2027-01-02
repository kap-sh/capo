"""Generated from Smithy shape ``com.amazonaws.ecs#CapacityProviderStatus``."""

from typing import Literal, TypeAlias, cast

CapacityProviderStatus: TypeAlias = Literal[
    "PROVISIONING",
    "ACTIVE",
    "DEPROVISIONING",
    "INACTIVE",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> CapacityProviderStatus:
    return cast(CapacityProviderStatus, data)
