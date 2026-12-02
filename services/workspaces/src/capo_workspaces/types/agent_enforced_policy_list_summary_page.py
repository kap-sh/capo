"""Generated from Smithy shape ``com.amazonaws.workspaces#AgentEnforcedPolicyListSummaryPage``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.agent_enforced_policy_list_summary

AgentEnforcedPolicyListSummaryPage: TypeAlias = list[
    "capo_workspaces.types.agent_enforced_policy_list_summary.AgentEnforcedPolicyListSummary"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AgentEnforcedPolicyListSummaryPage) -> list:
    import capo_workspaces.types.agent_enforced_policy_list_summary

    out: list = []
    for item in value:
        out.append(
            capo_workspaces.types.agent_enforced_policy_list_summary.serialize_aws_json_1_1(
                item
            )
        )
    return out


def deserialize_aws_json_1_1(data: list) -> AgentEnforcedPolicyListSummaryPage:
    import capo_workspaces.types.agent_enforced_policy_list_summary

    out: AgentEnforcedPolicyListSummaryPage = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.agent_enforced_policy_list_summary.deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgentEnforcedPolicyListSummaryPage) -> list:
    import capo_workspaces.types.agent_enforced_policy_list_summary

    out: list = []
    for item in value:
        out.append(
            capo_workspaces.types.agent_enforced_policy_list_summary.serialize_cbor(
                item
            )
        )
    return out


def deserialize_cbor(data: list) -> AgentEnforcedPolicyListSummaryPage:
    import capo_workspaces.types.agent_enforced_policy_list_summary

    out: AgentEnforcedPolicyListSummaryPage = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.agent_enforced_policy_list_summary.deserialize_cbor(
                item
            )
        )
    return out
