"""Generated from Smithy shape ``com.amazonaws.ssm#CloudConnectorFilterKey``."""

from typing import Literal, TypeAlias

CloudConnectorFilterKey: TypeAlias = Literal[
    "SubscriptionId",
    "TenantId",
    "ProjectId",
    "OrganizationId",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CloudConnectorFilterKey) -> str:
    return value
