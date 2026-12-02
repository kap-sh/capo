"""Generated from Smithy shape ``com.amazonaws.workspaces#GetAgenticWorkspaceConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.workspace_id


class GetAgenticWorkspaceConfigurationRequest(TypedDict, closed=True):
    workspace_id: "capo_workspaces.types.workspace_id.WorkspaceId"
    """<p>The identifier of the WorkSpace.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: GetAgenticWorkspaceConfigurationRequest) -> dict:
    out: dict = {}
    out["WorkspaceId"] = value["workspace_id"]
    return out


def deserialize_aws_json_1_1(data: dict) -> GetAgenticWorkspaceConfigurationRequest:
    out: GetAgenticWorkspaceConfigurationRequest = {}  # type: ignore[typeddict-item]
    if data.get("WorkspaceId") is not None:
        out["workspace_id"] = data["WorkspaceId"]
    else:
        out["workspace_id"] = ""
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GetAgenticWorkspaceConfigurationRequest) -> dict:
    out: dict = {}
    out["WorkspaceId"] = value["workspace_id"]
    return out


def deserialize_cbor(data: dict) -> GetAgenticWorkspaceConfigurationRequest:
    out: GetAgenticWorkspaceConfigurationRequest = {}  # type: ignore[typeddict-item]
    if data.get("WorkspaceId") is not None:
        out["workspace_id"] = data["WorkspaceId"]
    else:
        out["workspace_id"] = ""
    return out
