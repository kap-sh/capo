"""Generated from Smithy shape ``com.amazonaws.transfer#SecurityPolicyProtocols``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transfer.types.security_policy_protocol

SecurityPolicyProtocols: TypeAlias = list[
    "capo_transfer.types.security_policy_protocol.SecurityPolicyProtocol"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SecurityPolicyProtocols:
    import capo_transfer.types.security_policy_protocol

    out: SecurityPolicyProtocols = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_transfer.types.security_policy_protocol._deserialize_aws_json_1_1(item)
        )
    return out
