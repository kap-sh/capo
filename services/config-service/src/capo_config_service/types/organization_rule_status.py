"""Generated from Smithy shape ``com.amazonaws.configservice#OrganizationRuleStatus``."""

from typing import Literal, TypeAlias, cast

OrganizationRuleStatus: TypeAlias = Literal[
    "CREATE_SUCCESSFUL",
    "CREATE_IN_PROGRESS",
    "CREATE_FAILED",
    "DELETE_SUCCESSFUL",
    "DELETE_FAILED",
    "DELETE_IN_PROGRESS",
    "UPDATE_SUCCESSFUL",
    "UPDATE_IN_PROGRESS",
    "UPDATE_FAILED",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> OrganizationRuleStatus:
    return cast(OrganizationRuleStatus, data)
