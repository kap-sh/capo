"""Generated from Smithy shape ``com.amazonaws.transfer#SecurityPolicyOptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transfer.types.security_policy_option

SecurityPolicyOptions: TypeAlias = list[
    "capo_transfer.types.security_policy_option.SecurityPolicyOption"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SecurityPolicyOptions:
    return [item for item in data if item is not None]
