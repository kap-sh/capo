"""Generated from Smithy shape ``com.amazonaws.workspaces#AgenticPersonaConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.agent_enforced_policy_id
    import capo_workspaces.types.agent_runtime_id
    import capo_workspaces.types.agentic_connector_id_list
    import capo_workspaces.types.agentic_context_id_list
    import capo_workspaces.types.agentic_management_mode
    import capo_workspaces.types.agentic_model_id_list
    import capo_workspaces.types.agentic_persona_configuration_description
    import capo_workspaces.types.agentic_persona_configuration_id
    import capo_workspaces.types.agentic_persona_configuration_name
    import capo_workspaces.types.timestamp
    import capo_workspaces.types.workspace_enforced_policy_id


class AgenticPersonaConfiguration(TypedDict, closed=True):
    id: "capo_workspaces.types.agentic_persona_configuration_id.AgenticPersonaConfigurationId"
    """<p>The identifier of the persona configuration.</p>"""
    name: "capo_workspaces.types.agentic_persona_configuration_name.AgenticPersonaConfigurationName"
    """<p>The name of the persona configuration.</p>"""
    description: NotRequired[
        "capo_workspaces.types.agentic_persona_configuration_description.AgenticPersonaConfigurationDescription"
    ]
    """<p>The description of the persona configuration.</p>"""
    agent_runtime_id: "capo_workspaces.types.agent_runtime_id.AgentRuntimeId"
    """<p>The identifier of the agent runtime.</p>"""
    model_ids: "capo_workspaces.types.agentic_model_id_list.AgenticModelIdList"
    """<p>The identifiers of the models.</p>"""
    agentic_connector_ids: NotRequired[
        "capo_workspaces.types.agentic_connector_id_list.AgenticConnectorIdList"
    ]
    """<p>The identifiers of the connectors.</p>"""
    agentic_context_ids: NotRequired[
        "capo_workspaces.types.agentic_context_id_list.AgenticContextIdList"
    ]
    """<p>The identifiers of the contexts.</p>"""
    created_at: "capo_workspaces.types.timestamp.Timestamp"
    """<p>The time when the persona configuration was created.</p>"""
    workspace_enforced_policy_id: NotRequired[
        "capo_workspaces.types.workspace_enforced_policy_id.WorkspaceEnforcedPolicyId"
    ]
    """<p>The identifier of the WorkSpace-enforced policy.</p>"""
    agent_enforced_policy_id: NotRequired[
        "capo_workspaces.types.agent_enforced_policy_id.AgentEnforcedPolicyId"
    ]
    """<p>The identifier of the agent-enforced policy.</p>"""
    agentic_management_mode: NotRequired[
        "capo_workspaces.types.agentic_management_mode.AgenticManagementMode"
    ]
    """<p>The management mode of the persona configuration: <code>AMAZON_MANAGED</code> or <code>SELF_MANAGED</code>. For what each value means, see <code>CreateAgenticPersonaConfiguration</code>.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AgenticPersonaConfiguration) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    out["AgentRuntimeId"] = value["agent_runtime_id"]
    import capo_workspaces.types.agentic_model_id_list

    out["ModelIds"] = (
        capo_workspaces.types.agentic_model_id_list.serialize_aws_json_1_1(
            value["model_ids"]
        )
    )
    if "agentic_connector_ids" in value:
        import capo_workspaces.types.agentic_connector_id_list

        out["AgenticConnectorIds"] = (
            capo_workspaces.types.agentic_connector_id_list.serialize_aws_json_1_1(
                value["agentic_connector_ids"]
            )
        )
    if "agentic_context_ids" in value:
        import capo_workspaces.types.agentic_context_id_list

        out["AgenticContextIds"] = (
            capo_workspaces.types.agentic_context_id_list.serialize_aws_json_1_1(
                value["agentic_context_ids"]
            )
        )
    import capo_workspaces.types.timestamp

    out["CreatedAt"] = capo_workspaces.types.timestamp.serialize_aws_json_1_1(
        value["created_at"]
    )
    if "workspace_enforced_policy_id" in value:
        out["WorkspaceEnforcedPolicyId"] = value["workspace_enforced_policy_id"]
    if "agent_enforced_policy_id" in value:
        out["AgentEnforcedPolicyId"] = value["agent_enforced_policy_id"]
    if "agentic_management_mode" in value:
        import capo_workspaces.types.agentic_management_mode

        out["AgenticManagementMode"] = (
            capo_workspaces.types.agentic_management_mode.serialize_aws_json_1_1(
                value["agentic_management_mode"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> AgenticPersonaConfiguration:
    out: AgenticPersonaConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    else:
        out["id"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("AgentRuntimeId") is not None:
        out["agent_runtime_id"] = data["AgentRuntimeId"]
    else:
        out["agent_runtime_id"] = ""
    if data.get("ModelIds") is not None:
        import capo_workspaces.types.agentic_model_id_list

        out["model_ids"] = (
            capo_workspaces.types.agentic_model_id_list.deserialize_aws_json_1_1(
                data["ModelIds"]
            )
        )
    else:
        out["model_ids"] = []
    if data.get("AgenticConnectorIds") is not None:
        import capo_workspaces.types.agentic_connector_id_list

        out["agentic_connector_ids"] = (
            capo_workspaces.types.agentic_connector_id_list.deserialize_aws_json_1_1(
                data["AgenticConnectorIds"]
            )
        )
    if data.get("AgenticContextIds") is not None:
        import capo_workspaces.types.agentic_context_id_list

        out["agentic_context_ids"] = (
            capo_workspaces.types.agentic_context_id_list.deserialize_aws_json_1_1(
                data["AgenticContextIds"]
            )
        )
    if data.get("CreatedAt") is not None:
        import capo_workspaces.types.timestamp

        out["created_at"] = capo_workspaces.types.timestamp.deserialize_aws_json_1_1(
            data["CreatedAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("WorkspaceEnforcedPolicyId") is not None:
        out["workspace_enforced_policy_id"] = data["WorkspaceEnforcedPolicyId"]
    if data.get("AgentEnforcedPolicyId") is not None:
        out["agent_enforced_policy_id"] = data["AgentEnforcedPolicyId"]
    if data.get("AgenticManagementMode") is not None:
        import capo_workspaces.types.agentic_management_mode

        out["agentic_management_mode"] = (
            capo_workspaces.types.agentic_management_mode.deserialize_aws_json_1_1(
                data["AgenticManagementMode"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgenticPersonaConfiguration) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    out["AgentRuntimeId"] = value["agent_runtime_id"]
    import capo_workspaces.types.agentic_model_id_list

    out["ModelIds"] = capo_workspaces.types.agentic_model_id_list.serialize_cbor(
        value["model_ids"]
    )
    if "agentic_connector_ids" in value:
        import capo_workspaces.types.agentic_connector_id_list

        out["AgenticConnectorIds"] = (
            capo_workspaces.types.agentic_connector_id_list.serialize_cbor(
                value["agentic_connector_ids"]
            )
        )
    if "agentic_context_ids" in value:
        import capo_workspaces.types.agentic_context_id_list

        out["AgenticContextIds"] = (
            capo_workspaces.types.agentic_context_id_list.serialize_cbor(
                value["agentic_context_ids"]
            )
        )
    import capo_workspaces.types.timestamp

    out["CreatedAt"] = capo_workspaces.types.timestamp.serialize_cbor(
        value["created_at"]
    )
    if "workspace_enforced_policy_id" in value:
        out["WorkspaceEnforcedPolicyId"] = value["workspace_enforced_policy_id"]
    if "agent_enforced_policy_id" in value:
        out["AgentEnforcedPolicyId"] = value["agent_enforced_policy_id"]
    if "agentic_management_mode" in value:
        import capo_workspaces.types.agentic_management_mode

        out["AgenticManagementMode"] = (
            capo_workspaces.types.agentic_management_mode.serialize_cbor(
                value["agentic_management_mode"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> AgenticPersonaConfiguration:
    out: AgenticPersonaConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    else:
        out["id"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("AgentRuntimeId") is not None:
        out["agent_runtime_id"] = data["AgentRuntimeId"]
    else:
        out["agent_runtime_id"] = ""
    if data.get("ModelIds") is not None:
        import capo_workspaces.types.agentic_model_id_list

        out["model_ids"] = capo_workspaces.types.agentic_model_id_list.deserialize_cbor(
            data["ModelIds"]
        )
    else:
        out["model_ids"] = []
    if data.get("AgenticConnectorIds") is not None:
        import capo_workspaces.types.agentic_connector_id_list

        out["agentic_connector_ids"] = (
            capo_workspaces.types.agentic_connector_id_list.deserialize_cbor(
                data["AgenticConnectorIds"]
            )
        )
    if data.get("AgenticContextIds") is not None:
        import capo_workspaces.types.agentic_context_id_list

        out["agentic_context_ids"] = (
            capo_workspaces.types.agentic_context_id_list.deserialize_cbor(
                data["AgenticContextIds"]
            )
        )
    if data.get("CreatedAt") is not None:
        import capo_workspaces.types.timestamp

        out["created_at"] = capo_workspaces.types.timestamp.deserialize_cbor(
            data["CreatedAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("WorkspaceEnforcedPolicyId") is not None:
        out["workspace_enforced_policy_id"] = data["WorkspaceEnforcedPolicyId"]
    if data.get("AgentEnforcedPolicyId") is not None:
        out["agent_enforced_policy_id"] = data["AgentEnforcedPolicyId"]
    if data.get("AgenticManagementMode") is not None:
        import capo_workspaces.types.agentic_management_mode

        out["agentic_management_mode"] = (
            capo_workspaces.types.agentic_management_mode.deserialize_cbor(
                data["AgenticManagementMode"]
            )
        )
    return out
