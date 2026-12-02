"""Generated from Smithy shape ``com.amazonaws.workspaces#WorkspaceModel``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.model_id
    import capo_workspaces.types.model_name


class WorkspaceModel(TypedDict, closed=True):
    id: "capo_workspaces.types.model_id.ModelId"
    """<p>The identifier of the model.</p>"""
    name: "capo_workspaces.types.model_name.ModelName"
    """<p>The name of the model.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: WorkspaceModel) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    out["Name"] = value["name"]
    return out


def deserialize_aws_json_1_1(data: dict) -> WorkspaceModel:
    out: WorkspaceModel = {}  # type: ignore[typeddict-item]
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
def serialize_cbor(value: WorkspaceModel) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    out["Name"] = value["name"]
    return out


def deserialize_cbor(data: dict) -> WorkspaceModel:
    out: WorkspaceModel = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    else:
        out["id"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    return out
