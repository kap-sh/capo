"""Generated from Smithy shape ``com.amazonaws.workspaces#AgenticWorkspaceConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_workspaces.errors import DeserializationError

if TYPE_CHECKING:
    import capo_workspaces.types.agent_enforced_policy_association
    import capo_workspaces.types.agentic_management_mode
    import capo_workspaces.types.agentic_runtime_state
    import capo_workspaces.types.workspace_agent_runtime
    import capo_workspaces.types.workspace_agentic_connector_list
    import capo_workspaces.types.workspace_agentic_context_list
    import capo_workspaces.types.workspace_enforced_policy_association
    import capo_workspaces.types.workspace_model_list


class AgenticWorkspaceConfiguration(TypedDict, closed=True):
    models: "capo_workspaces.types.workspace_model_list.WorkspaceModelList"
    """<p>The models associated with the WorkSpace.</p>"""
    agent_runtime: "capo_workspaces.types.workspace_agent_runtime.WorkspaceAgentRuntime"
    """<p>The agent runtime of the WorkSpace.</p>"""
    connectors: NotRequired[
        "capo_workspaces.types.workspace_agentic_connector_list.WorkspaceAgenticConnectorList"
    ]
    """<p>The connectors associated with the WorkSpace.</p>"""
    contexts: NotRequired[
        "capo_workspaces.types.workspace_agentic_context_list.WorkspaceAgenticContextList"
    ]
    """<p>The contexts associated with the WorkSpace.</p>"""
    workspace_enforced_policy: NotRequired[
        "capo_workspaces.types.workspace_enforced_policy_association.WorkspaceEnforcedPolicyAssociation"
    ]
    """<p>The WorkSpace-enforced policy associated with the WorkSpace. This field is absent if none is associated.</p>"""
    agent_enforced_policy: NotRequired[
        "capo_workspaces.types.agent_enforced_policy_association.AgentEnforcedPolicyAssociation"
    ]
    """<p>The agent-enforced policy associated with the WorkSpace. This field is absent if none is associated.</p>"""
    agentic_runtime_state: NotRequired[
        "capo_workspaces.types.agentic_runtime_state.AgenticRuntimeState"
    ]
    """<p>The health of the agent on the WorkSpace. This field isn't returned if the service can't get the agent's health.</p>"""
    agentic_management_mode: NotRequired[
        "capo_workspaces.types.agentic_management_mode.AgenticManagementMode"
    ]
    """<p>The management mode of the persona configuration that the WorkSpace was created from.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AgenticWorkspaceConfiguration:
    out: AgenticWorkspaceConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("Models") is not None:
        import capo_workspaces.types.workspace_model_list

        out["models"] = (
            capo_workspaces.types.workspace_model_list._deserialize_aws_json_1_1(
                data["Models"]
            )
        )
    else:
        out["models"] = []
    if data.get("AgentRuntime") is not None:
        import capo_workspaces.types.workspace_agent_runtime

        out["agent_runtime"] = (
            capo_workspaces.types.workspace_agent_runtime._deserialize_aws_json_1_1(
                data["AgentRuntime"]
            )
        )
    else:
        raise DeserializationError(
            "AgenticWorkspaceConfiguration.agent_runtime required"
        )
    if data.get("Connectors") is not None:
        import capo_workspaces.types.workspace_agentic_connector_list

        out["connectors"] = (
            capo_workspaces.types.workspace_agentic_connector_list._deserialize_aws_json_1_1(
                data["Connectors"]
            )
        )
    if data.get("Contexts") is not None:
        import capo_workspaces.types.workspace_agentic_context_list

        out["contexts"] = (
            capo_workspaces.types.workspace_agentic_context_list._deserialize_aws_json_1_1(
                data["Contexts"]
            )
        )
    if data.get("WorkspaceEnforcedPolicy") is not None:
        import capo_workspaces.types.workspace_enforced_policy_association

        out["workspace_enforced_policy"] = (
            capo_workspaces.types.workspace_enforced_policy_association._deserialize_aws_json_1_1(
                data["WorkspaceEnforcedPolicy"]
            )
        )
    if data.get("AgentEnforcedPolicy") is not None:
        import capo_workspaces.types.agent_enforced_policy_association

        out["agent_enforced_policy"] = (
            capo_workspaces.types.agent_enforced_policy_association._deserialize_aws_json_1_1(
                data["AgentEnforcedPolicy"]
            )
        )
    if data.get("AgenticRuntimeState") is not None:
        import capo_workspaces.types.agentic_runtime_state

        out["agentic_runtime_state"] = (
            capo_workspaces.types.agentic_runtime_state._deserialize_aws_json_1_1(
                data["AgenticRuntimeState"]
            )
        )
    if data.get("AgenticManagementMode") is not None:
        import capo_workspaces.types.agentic_management_mode

        out["agentic_management_mode"] = (
            capo_workspaces.types.agentic_management_mode._deserialize_aws_json_1_1(
                data["AgenticManagementMode"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> AgenticWorkspaceConfiguration:
    out: AgenticWorkspaceConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("Models") is not None:
        import capo_workspaces.types.workspace_model_list

        out["models"] = capo_workspaces.types.workspace_model_list._deserialize_cbor(
            data["Models"]
        )
    else:
        out["models"] = []
    if data.get("AgentRuntime") is not None:
        import capo_workspaces.types.workspace_agent_runtime

        out["agent_runtime"] = (
            capo_workspaces.types.workspace_agent_runtime._deserialize_cbor(
                data["AgentRuntime"]
            )
        )
    else:
        raise DeserializationError(
            "AgenticWorkspaceConfiguration.agent_runtime required"
        )
    if data.get("Connectors") is not None:
        import capo_workspaces.types.workspace_agentic_connector_list

        out["connectors"] = (
            capo_workspaces.types.workspace_agentic_connector_list._deserialize_cbor(
                data["Connectors"]
            )
        )
    if data.get("Contexts") is not None:
        import capo_workspaces.types.workspace_agentic_context_list

        out["contexts"] = (
            capo_workspaces.types.workspace_agentic_context_list._deserialize_cbor(
                data["Contexts"]
            )
        )
    if data.get("WorkspaceEnforcedPolicy") is not None:
        import capo_workspaces.types.workspace_enforced_policy_association

        out["workspace_enforced_policy"] = (
            capo_workspaces.types.workspace_enforced_policy_association._deserialize_cbor(
                data["WorkspaceEnforcedPolicy"]
            )
        )
    if data.get("AgentEnforcedPolicy") is not None:
        import capo_workspaces.types.agent_enforced_policy_association

        out["agent_enforced_policy"] = (
            capo_workspaces.types.agent_enforced_policy_association._deserialize_cbor(
                data["AgentEnforcedPolicy"]
            )
        )
    if data.get("AgenticRuntimeState") is not None:
        import capo_workspaces.types.agentic_runtime_state

        out["agentic_runtime_state"] = (
            capo_workspaces.types.agentic_runtime_state._deserialize_cbor(
                data["AgenticRuntimeState"]
            )
        )
    if data.get("AgenticManagementMode") is not None:
        import capo_workspaces.types.agentic_management_mode

        out["agentic_management_mode"] = (
            capo_workspaces.types.agentic_management_mode._deserialize_cbor(
                data["AgenticManagementMode"]
            )
        )
    return out
