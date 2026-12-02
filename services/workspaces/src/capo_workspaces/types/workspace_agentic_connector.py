"""Generated from Smithy shape ``com.amazonaws.workspaces#WorkspaceAgenticConnector``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_connector_id
    import capo_workspaces.types.agentic_connector_name


class WorkspaceAgenticConnector(TypedDict, closed=True):
    id: "capo_workspaces.types.agentic_connector_id.AgenticConnectorId"
    """<p>The identifier of the connector.</p>"""
    name: "capo_workspaces.types.agentic_connector_name.AgenticConnectorName"
    """<p>The name of the connector.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: WorkspaceAgenticConnector) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    out["Name"] = value["name"]
    return out


def deserialize_aws_json_1_1(data: dict) -> WorkspaceAgenticConnector:
    out: WorkspaceAgenticConnector = {}  # type: ignore[typeddict-item]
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
def serialize_cbor(value: WorkspaceAgenticConnector) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    out["Name"] = value["name"]
    return out


def deserialize_cbor(data: dict) -> WorkspaceAgenticConnector:
    out: WorkspaceAgenticConnector = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    else:
        out["id"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    return out
