"""Generated from Smithy shape ``com.amazonaws.workspaces#CreateAgenticPersonaConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.agent_enforced_policy_id
    import capo_workspaces.types.agentic_connector_id_list
    import capo_workspaces.types.agentic_context_id_list
    import capo_workspaces.types.agentic_management_mode
    import capo_workspaces.types.agentic_model_id_list
    import capo_workspaces.types.agentic_persona_configuration_description
    import capo_workspaces.types.agentic_persona_configuration_name
    import capo_workspaces.types.idempotency_token
    import capo_workspaces.types.tag_list
    import capo_workspaces.types.workspace_enforced_policy_id


class CreateAgenticPersonaConfigurationRequest(TypedDict, closed=True):
    client_token: NotRequired[
        "capo_workspaces.types.idempotency_token.IdempotencyToken"
    ]
    """<p>A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If this token matches a previous request with the same parameters, the service returns the result of that request and doesn't create another persona configuration.</p> <p>If you reuse the token with different parameters, the operation returns <code>ValidationException</code>. If you deleted the persona configuration created with this token, the operation returns <code>ResourceNotFoundException</code>.</p>"""
    name: "capo_workspaces.types.agentic_persona_configuration_name.AgenticPersonaConfigurationName"
    """<p>The name of the persona configuration.</p>"""
    description: NotRequired[
        "capo_workspaces.types.agentic_persona_configuration_description.AgenticPersonaConfigurationDescription"
    ]
    """<p>The description of the persona configuration.</p>"""
    model_ids: "capo_workspaces.types.agentic_model_id_list.AgenticModelIdList"
    """<p>The identifiers of the models that WorkSpaces created with this configuration can use. Specify 1–25 models. The models must be on your account's model list.</p>"""
    agentic_connector_ids: NotRequired[
        "capo_workspaces.types.agentic_connector_id_list.AgenticConnectorIdList"
    ]
    """<p>The identifiers of the connectors to add to WorkSpaces created with this configuration. The connectors must be activated for your account.</p>"""
    agentic_context_ids: NotRequired[
        "capo_workspaces.types.agentic_context_id_list.AgenticContextIdList"
    ]
    """<p>The identifiers of the contexts to add to WorkSpaces created with this configuration.</p>"""
    workspace_enforced_policy_id: NotRequired[
        "capo_workspaces.types.workspace_enforced_policy_id.WorkspaceEnforcedPolicyId"
    ]
    """<p>The identifier of the WorkSpace-enforced policy to apply to WorkSpaces created with this configuration.</p>"""
    agent_enforced_policy_id: NotRequired[
        "capo_workspaces.types.agent_enforced_policy_id.AgentEnforcedPolicyId"
    ]
    """<p>The identifier of the agent-enforced policy to apply to WorkSpaces created with this configuration.</p>"""
    agentic_management_mode: NotRequired[
        "capo_workspaces.types.agentic_management_mode.AgenticManagementMode"
    ]
    """<p>The management mode of WorkSpaces that you create with this persona configuration. The management mode specifies who manages the agent. Valid values:</p> <ul> <li> <p> <code>AMAZON_MANAGED</code> – WorkSpaces applies the configuration's models, connectors, contexts, and policies to the WorkSpace, and routes the agent's model requests through the WorkSpaces gateway.</p> </li> <li> <p> <code>SELF_MANAGED</code> – You manage how the agent is configured and used, and users sign in with the methods that you allow. WorkSpaces stores the configuration but doesn't apply any of it or use the WorkSpaces gateway. WorkSpaces that you create with this configuration don't enforce its WorkSpace-enforced or agent-enforced policies.</p> </li> </ul> <p>If you don't specify a management mode, the persona configuration is <code>AMAZON_MANAGED</code>.</p> <p>You can't change the management mode after you create the configuration.</p>"""
    tags: NotRequired["capo_workspaces.types.tag_list.TagList"]
    """<p>The tags to add to the persona configuration.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CreateAgenticPersonaConfigurationRequest) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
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
    if "tags" in value:
        import capo_workspaces.types.tag_list

        out["Tags"] = capo_workspaces.types.tag_list.serialize_aws_json_1_1(
            value["tags"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> CreateAgenticPersonaConfigurationRequest:
    out: CreateAgenticPersonaConfigurationRequest = {}  # type: ignore[typeddict-item]
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("Description") is not None:
        out["description"] = data["Description"]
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
    if data.get("Tags") is not None:
        import capo_workspaces.types.tag_list

        out["tags"] = capo_workspaces.types.tag_list.deserialize_aws_json_1_1(
            data["Tags"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CreateAgenticPersonaConfigurationRequest) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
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
    if "tags" in value:
        import capo_workspaces.types.tag_list

        out["Tags"] = capo_workspaces.types.tag_list.serialize_cbor(value["tags"])
    return out


def deserialize_cbor(data: dict) -> CreateAgenticPersonaConfigurationRequest:
    out: CreateAgenticPersonaConfigurationRequest = {}  # type: ignore[typeddict-item]
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("Description") is not None:
        out["description"] = data["Description"]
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
    if data.get("Tags") is not None:
        import capo_workspaces.types.tag_list

        out["tags"] = capo_workspaces.types.tag_list.deserialize_cbor(data["Tags"])
    return out
