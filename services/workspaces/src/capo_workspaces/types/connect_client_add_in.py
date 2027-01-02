"""Generated from Smithy shape ``com.amazonaws.workspaces#ConnectClientAddIn``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.add_in_name
    import capo_workspaces.types.add_in_url
    import capo_workspaces.types.amazon_uuid
    import capo_workspaces.types.directory_id


class ConnectClientAddIn(TypedDict, closed=True):
    add_in_id: NotRequired["capo_workspaces.types.amazon_uuid.AmazonUuid"]
    """<p>The client add-in identifier.</p>"""
    resource_id: NotRequired["capo_workspaces.types.directory_id.DirectoryId"]
    """<p>The directory identifier for which the client add-in is configured.</p>"""
    name: NotRequired["capo_workspaces.types.add_in_name.AddInName"]
    """<p>The name of the client add in.</p>"""
    url: NotRequired["capo_workspaces.types.add_in_url.AddInUrl"]
    """<p>The endpoint URL of the client add-in.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ConnectClientAddIn:
    out: ConnectClientAddIn = {}  # type: ignore[typeddict-item]
    if data.get("AddInId") is not None:
        out["add_in_id"] = data["AddInId"]
    if data.get("ResourceId") is not None:
        out["resource_id"] = data["ResourceId"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("URL") is not None:
        out["url"] = data["URL"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ConnectClientAddIn:
    out: ConnectClientAddIn = {}  # type: ignore[typeddict-item]
    if data.get("AddInId") is not None:
        out["add_in_id"] = data["AddInId"]
    if data.get("ResourceId") is not None:
        out["resource_id"] = data["ResourceId"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("URL") is not None:
        out["url"] = data["URL"]
    return out
