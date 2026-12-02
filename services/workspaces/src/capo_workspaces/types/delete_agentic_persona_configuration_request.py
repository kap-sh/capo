"""Generated from Smithy shape ``com.amazonaws.workspaces#DeleteAgenticPersonaConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_persona_configuration_id


class DeleteAgenticPersonaConfigurationRequest(TypedDict, closed=True):
    agentic_persona_configuration_id: "capo_workspaces.types.agentic_persona_configuration_id.AgenticPersonaConfigurationId"
    """<p>The identifier of the persona configuration.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DeleteAgenticPersonaConfigurationRequest) -> dict:
    out: dict = {}
    out["AgenticPersonaConfigurationId"] = value["agentic_persona_configuration_id"]
    return out


def deserialize_aws_json_1_1(data: dict) -> DeleteAgenticPersonaConfigurationRequest:
    out: DeleteAgenticPersonaConfigurationRequest = {}  # type: ignore[typeddict-item]
    if data.get("AgenticPersonaConfigurationId") is not None:
        out["agentic_persona_configuration_id"] = data["AgenticPersonaConfigurationId"]
    else:
        out["agentic_persona_configuration_id"] = ""
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DeleteAgenticPersonaConfigurationRequest) -> dict:
    out: dict = {}
    out["AgenticPersonaConfigurationId"] = value["agentic_persona_configuration_id"]
    return out


def deserialize_cbor(data: dict) -> DeleteAgenticPersonaConfigurationRequest:
    out: DeleteAgenticPersonaConfigurationRequest = {}  # type: ignore[typeddict-item]
    if data.get("AgenticPersonaConfigurationId") is not None:
        out["agentic_persona_configuration_id"] = data["AgenticPersonaConfigurationId"]
    else:
        out["agentic_persona_configuration_id"] = ""
    return out
