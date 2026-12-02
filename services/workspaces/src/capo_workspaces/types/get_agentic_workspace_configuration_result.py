"""Generated from Smithy shape ``com.amazonaws.workspaces#GetAgenticWorkspaceConfigurationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_workspaces.errors import DeserializationError

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_workspace_configuration


class GetAgenticWorkspaceConfigurationResult(TypedDict, closed=True):
    agentic_workspace_configuration: "capo_workspaces.types.agentic_workspace_configuration.AgenticWorkspaceConfiguration"
    """<p>The agentic configuration of the WorkSpace.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: GetAgenticWorkspaceConfigurationResult) -> dict:
    out: dict = {}
    import capo_workspaces.types.agentic_workspace_configuration

    out["AgenticWorkspaceConfiguration"] = (
        capo_workspaces.types.agentic_workspace_configuration.serialize_aws_json_1_1(
            value["agentic_workspace_configuration"]
        )
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> GetAgenticWorkspaceConfigurationResult:
    out: GetAgenticWorkspaceConfigurationResult = {}  # type: ignore[typeddict-item]
    if data.get("AgenticWorkspaceConfiguration") is not None:
        import capo_workspaces.types.agentic_workspace_configuration

        out["agentic_workspace_configuration"] = (
            capo_workspaces.types.agentic_workspace_configuration.deserialize_aws_json_1_1(
                data["AgenticWorkspaceConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "GetAgenticWorkspaceConfigurationResult.agentic_workspace_configuration required"
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GetAgenticWorkspaceConfigurationResult) -> dict:
    out: dict = {}
    import capo_workspaces.types.agentic_workspace_configuration

    out["AgenticWorkspaceConfiguration"] = (
        capo_workspaces.types.agentic_workspace_configuration.serialize_cbor(
            value["agentic_workspace_configuration"]
        )
    )
    return out


def deserialize_cbor(data: dict) -> GetAgenticWorkspaceConfigurationResult:
    out: GetAgenticWorkspaceConfigurationResult = {}  # type: ignore[typeddict-item]
    if data.get("AgenticWorkspaceConfiguration") is not None:
        import capo_workspaces.types.agentic_workspace_configuration

        out["agentic_workspace_configuration"] = (
            capo_workspaces.types.agentic_workspace_configuration.deserialize_cbor(
                data["AgenticWorkspaceConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "GetAgenticWorkspaceConfigurationResult.agentic_workspace_configuration required"
        )
    return out
