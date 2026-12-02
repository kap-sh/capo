"""Generated from Smithy shape ``com.amazonaws.acm#ProvisioningStatusReasonCode``."""

from typing import Literal, TypeAlias, cast

"""The cause of a provisioning failure. Values can be added; clients must accept values they do not know."""
ProvisioningStatusReasonCode: TypeAlias = Literal[
    "TRUSTED_ACCESS_DISABLED",
    "INTERNAL_FAILURE",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ProvisioningStatusReasonCode) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> ProvisioningStatusReasonCode:
    return cast(ProvisioningStatusReasonCode, data)
