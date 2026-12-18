"""Generated from Smithy shape ``com.amazonaws.networkmanager#UpdateNetworkScopeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.network_scope_id
    import capo_networkmanager.types.network_scope_region_list
    import capo_networkmanager.types.resource_name


class UpdateNetworkScopeRequest(TypedDict, closed=True):
    network_scope_id: "capo_networkmanager.types.network_scope_id.NetworkScopeId"
    """<p>The ID of the network scope to update.</p>"""
    name: NotRequired["capo_networkmanager.types.resource_name.ResourceName"]
    """<p>The new name of the network scope. The name can be up to 128 characters long and can contain letters, numbers, and spaces, as well as the following characters: . _ : / + = @ -. If you omit this parameter, the name is unchanged.</p>"""
    network_scope_regions: NotRequired[
        "capo_networkmanager.types.network_scope_region_list.NetworkScopeRegionList"
    ]
    """<p>The complete set of AWS Regions for the network scope. The Regions that you specify replace the existing Regions of the network scope. Each Region must be one where AWS Ops Agent for networking is available. If you omit this parameter, the Regions are unchanged.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateNetworkScopeRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "network_scope_regions" in value:
        import capo_networkmanager.types.network_scope_region_list

        out["NetworkScopeRegions"] = (
            capo_networkmanager.types.network_scope_region_list.serialize_json(
                value["network_scope_regions"]
            )
        )
    return out


def deserialize_json(data: dict) -> UpdateNetworkScopeRequest:
    out: UpdateNetworkScopeRequest = {}  # type: ignore[typeddict-item]
    if data.get("NetworkScopeId") is not None:
        out["network_scope_id"] = data["NetworkScopeId"]
    else:
        out["network_scope_id"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("NetworkScopeRegions") is not None:
        import capo_networkmanager.types.network_scope_region_list

        out["network_scope_regions"] = (
            capo_networkmanager.types.network_scope_region_list.deserialize_json(
                data["NetworkScopeRegions"]
            )
        )
    return out
