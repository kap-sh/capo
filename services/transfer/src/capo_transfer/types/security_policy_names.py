"""Generated from Smithy shape ``com.amazonaws.transfer#SecurityPolicyNames``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transfer.types.security_policy_name

SecurityPolicyNames: TypeAlias = list[
    "capo_transfer.types.security_policy_name.SecurityPolicyName"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SecurityPolicyNames:
    return [item for item in data if item is not None]
