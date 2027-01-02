"""Generated from Smithy shape ``com.amazonaws.workspaces#AgentEnforcedPolicyListSummaryPage``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.agent_enforced_policy_list_summary

AgentEnforcedPolicyListSummaryPage: TypeAlias = list[
    "capo_workspaces.types.agent_enforced_policy_list_summary.AgentEnforcedPolicyListSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AgentEnforcedPolicyListSummaryPage:
    import capo_workspaces.types.agent_enforced_policy_list_summary

    out: AgentEnforcedPolicyListSummaryPage = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.agent_enforced_policy_list_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AgentEnforcedPolicyListSummaryPage:
    import capo_workspaces.types.agent_enforced_policy_list_summary

    out: AgentEnforcedPolicyListSummaryPage = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.agent_enforced_policy_list_summary._deserialize_cbor(
                item
            )
        )
    return out
