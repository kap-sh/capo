"""Generated from Smithy shape ``com.amazonaws.workspaces#CreateConnectClientAddInRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.add_in_name
    import capo_workspaces.types.add_in_url
    import capo_workspaces.types.directory_id


class CreateConnectClientAddInRequest(TypedDict, closed=True):
    resource_id: "capo_workspaces.types.directory_id.DirectoryId"
    """<p>The directory identifier for which to configure the client add-in.</p>"""
    name: "capo_workspaces.types.add_in_name.AddInName"
    """<p>The name of the client add-in.</p>"""
    url: "capo_workspaces.types.add_in_url.AddInUrl"
    """<p>The endpoint URL of the Connect Customer client add-in.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateConnectClientAddInRequest) -> dict:
    out: dict = {}
    out["ResourceId"] = value["resource_id"]
    out["Name"] = value["name"]
    out["URL"] = value["url"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CreateConnectClientAddInRequest) -> dict:
    out: dict = {}
    out["ResourceId"] = value["resource_id"]
    out["Name"] = value["name"]
    out["URL"] = value["url"]
    return out
