"""Generated from Smithy shape ``com.amazonaws.workspaces#AgentEnforcedPolicyList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.agent_enforced_policy

AgentEnforcedPolicyList: TypeAlias = list[
    "capo_workspaces.types.agent_enforced_policy.AgentEnforcedPolicy"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AgentEnforcedPolicyList:
    import capo_workspaces.types.agent_enforced_policy

    out: AgentEnforcedPolicyList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.agent_enforced_policy._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AgentEnforcedPolicyList:
    import capo_workspaces.types.agent_enforced_policy

    out: AgentEnforcedPolicyList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_workspaces.types.agent_enforced_policy._deserialize_cbor(item))
    return out


def _redact_sensitive(value: AgentEnforcedPolicyList) -> list[Any]:
    import capo_workspaces.types.agent_enforced_policy

    return [
        capo_workspaces.types.agent_enforced_policy._redact_sensitive(item)
        for item in value
    ]
