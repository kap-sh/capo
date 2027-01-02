"""Generated from Smithy shape ``com.amazonaws.fms#SecurityGroupRemediationActions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fms.types.security_group_remediation_action

SecurityGroupRemediationActions: TypeAlias = list[
    "capo_fms.types.security_group_remediation_action.SecurityGroupRemediationAction"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SecurityGroupRemediationActions:
    import capo_fms.types.security_group_remediation_action

    out: SecurityGroupRemediationActions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_fms.types.security_group_remediation_action._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> SecurityGroupRemediationActions:
    import capo_fms.types.security_group_remediation_action

    out: SecurityGroupRemediationActions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_fms.types.security_group_remediation_action._deserialize_cbor(item)
        )
    return out
