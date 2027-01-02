"""Generated from Smithy shape ``com.amazonaws.workspaces#BatchGetAgentEnforcedPolicyResult``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.agent_enforced_policy_error_list
    import capo_workspaces.types.agent_enforced_policy_list


class BatchGetAgentEnforcedPolicyResult(TypedDict, closed=True):
    policies: "capo_workspaces.types.agent_enforced_policy_list.AgentEnforcedPolicyList"
    """<p>The policies.</p>"""
    errors: "capo_workspaces.types.agent_enforced_policy_error_list.AgentEnforcedPolicyErrorList"
    """<p>The identifiers that the service couldn't return, with the reason for each.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchGetAgentEnforcedPolicyResult:
    out: BatchGetAgentEnforcedPolicyResult = {}  # type: ignore[typeddict-item]
    if data.get("Policies") is not None:
        import capo_workspaces.types.agent_enforced_policy_list

        out["policies"] = (
            capo_workspaces.types.agent_enforced_policy_list._deserialize_aws_json_1_1(
                data["Policies"]
            )
        )
    else:
        out["policies"] = []
    if data.get("Errors") is not None:
        import capo_workspaces.types.agent_enforced_policy_error_list

        out["errors"] = (
            capo_workspaces.types.agent_enforced_policy_error_list._deserialize_aws_json_1_1(
                data["Errors"]
            )
        )
    else:
        out["errors"] = []
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> BatchGetAgentEnforcedPolicyResult:
    out: BatchGetAgentEnforcedPolicyResult = {}  # type: ignore[typeddict-item]
    if data.get("Policies") is not None:
        import capo_workspaces.types.agent_enforced_policy_list

        out["policies"] = (
            capo_workspaces.types.agent_enforced_policy_list._deserialize_cbor(
                data["Policies"]
            )
        )
    else:
        out["policies"] = []
    if data.get("Errors") is not None:
        import capo_workspaces.types.agent_enforced_policy_error_list

        out["errors"] = (
            capo_workspaces.types.agent_enforced_policy_error_list._deserialize_cbor(
                data["Errors"]
            )
        )
    else:
        out["errors"] = []
    return out


def _redact_sensitive(value: BatchGetAgentEnforcedPolicyResult) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "policies" in value:
        import capo_workspaces.types.agent_enforced_policy_list

        out["policies"] = (
            capo_workspaces.types.agent_enforced_policy_list._redact_sensitive(
                value["policies"]
            )
        )
    return out
