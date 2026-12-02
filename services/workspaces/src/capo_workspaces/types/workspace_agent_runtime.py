"""Generated from Smithy shape ``com.amazonaws.workspaces#WorkspaceAgentRuntime``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.agent_runtime_id
    import capo_workspaces.types.agent_runtime_name


class WorkspaceAgentRuntime(TypedDict, closed=True):
    id: "capo_workspaces.types.agent_runtime_id.AgentRuntimeId"
    """<p>The identifier of the agent runtime.</p>"""
    name: "capo_workspaces.types.agent_runtime_name.AgentRuntimeName"
    """<p>The name of the agent runtime.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: WorkspaceAgentRuntime) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    out["Name"] = value["name"]
    return out


def deserialize_aws_json_1_1(data: dict) -> WorkspaceAgentRuntime:
    out: WorkspaceAgentRuntime = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    else:
        out["id"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: WorkspaceAgentRuntime) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    out["Name"] = value["name"]
    return out


def deserialize_cbor(data: dict) -> WorkspaceAgentRuntime:
    out: WorkspaceAgentRuntime = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    else:
        out["id"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    return out
