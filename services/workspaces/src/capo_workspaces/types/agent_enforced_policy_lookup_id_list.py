"""Generated from Smithy shape ``com.amazonaws.workspaces#AgentEnforcedPolicyLookupIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.agent_enforced_policy_id

AgentEnforcedPolicyLookupIdList: TypeAlias = list[
    "capo_workspaces.types.agent_enforced_policy_id.AgentEnforcedPolicyId"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AgentEnforcedPolicyLookupIdList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AgentEnforcedPolicyLookupIdList) -> list:
    return list(value)
