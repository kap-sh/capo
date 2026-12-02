"""Generated from Smithy shape ``com.amazonaws.workspaces#AgentEnforcedPolicyLookupIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.agent_enforced_policy_id

AgentEnforcedPolicyLookupIdList: TypeAlias = list[
    "capo_workspaces.types.agent_enforced_policy_id.AgentEnforcedPolicyId"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AgentEnforcedPolicyLookupIdList) -> list:
    return list(value)


def deserialize_aws_json_1_1(data: list) -> AgentEnforcedPolicyLookupIdList:
    return [item for item in data if item is not None]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgentEnforcedPolicyLookupIdList) -> list:
    return list(value)


def deserialize_cbor(data: list) -> AgentEnforcedPolicyLookupIdList:
    return [item for item in data if item is not None]
