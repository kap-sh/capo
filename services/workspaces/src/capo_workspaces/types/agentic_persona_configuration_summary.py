"""Generated from Smithy shape ``com.amazonaws.workspaces#AgenticPersonaConfigurationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_management_mode
    import capo_workspaces.types.agentic_persona_configuration_description
    import capo_workspaces.types.agentic_persona_configuration_id
    import capo_workspaces.types.agentic_persona_configuration_name


class AgenticPersonaConfigurationSummary(TypedDict, closed=True):
    id: "capo_workspaces.types.agentic_persona_configuration_id.AgenticPersonaConfigurationId"
    """<p>The identifier of the persona configuration.</p>"""
    name: "capo_workspaces.types.agentic_persona_configuration_name.AgenticPersonaConfigurationName"
    """<p>The name of the persona configuration.</p>"""
    description: NotRequired[
        "capo_workspaces.types.agentic_persona_configuration_description.AgenticPersonaConfigurationDescription"
    ]
    """<p>The description of the persona configuration.</p>"""
    agentic_management_mode: NotRequired[
        "capo_workspaces.types.agentic_management_mode.AgenticManagementMode"
    ]
    """<p>The management mode of the persona configuration.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AgenticPersonaConfigurationSummary:
    out: AgenticPersonaConfigurationSummary = {}  # type: ignore[typeddict-item]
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
    if data.get("AgenticManagementMode") is not None:
        import capo_workspaces.types.agentic_management_mode

        out["agentic_management_mode"] = (
            capo_workspaces.types.agentic_management_mode._deserialize_aws_json_1_1(
                data["AgenticManagementMode"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> AgenticPersonaConfigurationSummary:
    out: AgenticPersonaConfigurationSummary = {}  # type: ignore[typeddict-item]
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
    if data.get("AgenticManagementMode") is not None:
        import capo_workspaces.types.agentic_management_mode

        out["agentic_management_mode"] = (
            capo_workspaces.types.agentic_management_mode._deserialize_cbor(
                data["AgenticManagementMode"]
            )
        )
    return out
