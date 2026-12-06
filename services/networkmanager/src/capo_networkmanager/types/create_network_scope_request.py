"""Generated from Smithy shape ``com.amazonaws.networkmanager#CreateNetworkScopeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.client_token
    import capo_networkmanager.types.network_scope_access_mode
    import capo_networkmanager.types.network_scope_region_list
    import capo_networkmanager.types.resource_name
    import capo_networkmanager.types.tag_list


class CreateNetworkScopeRequest(TypedDict, closed=True):
    name: "capo_networkmanager.types.resource_name.ResourceName"
    """<p>The name of the network scope. The name can be up to 128 characters long and can contain letters, numbers, and spaces, as well as the following characters: . _ : / + = @ -</p>"""
    access_mode: (
        "capo_networkmanager.types.network_scope_access_mode.NetworkScopeAccessMode"
    )
    """<p>How the network scope admits principals. Each principal must be the ID of an AWS account that has the AWS Network Manager service-linked role. With <code>ACCOUNTS</code>, the account can be any AWS account. With <code>ORGANIZATIONS</code>, the account that owns the network scope must be the management account or a delegated administrator for AWS Network Manager in its organization, and each principal must be an active member account of that organization. A delegated administrator can't add the management account. You choose the access mode when you create the network scope, and you can't change it.</p>"""
    network_scope_regions: (
        "capo_networkmanager.types.network_scope_region_list.NetworkScopeRegionList"
    )
    """<p>The AWS Regions that the network scope covers. Each Region must be one where AWS Ops Agent for networking is available and can appear only once.</p>"""
    tags: NotRequired["capo_networkmanager.types.tag_list.TagList"]
    """<p>The tags to apply to the resource during creation.</p>"""
    client_token: NotRequired["capo_networkmanager.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you retry within 8 hours with the same client token and the same parameters, the operation returns the network scope that the first request created. If that network scope no longer exists, the operation returns <code>ConflictException</code>, and you need a new client token. If you reuse a client token with different parameters, the operation returns <code>ValidationException</code>. If you don't specify a client token, the AWS SDK generates one.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateNetworkScopeRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    import capo_networkmanager.types.network_scope_access_mode

    out["AccessMode"] = (
        capo_networkmanager.types.network_scope_access_mode.serialize_json(
            value["access_mode"]
        )
    )
    import capo_networkmanager.types.network_scope_region_list

    out["NetworkScopeRegions"] = (
        capo_networkmanager.types.network_scope_region_list.serialize_json(
            value["network_scope_regions"]
        )
    )
    if "tags" in value:
        import capo_networkmanager.types.tag_list

        out["Tags"] = capo_networkmanager.types.tag_list.serialize_json(value["tags"])
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    return out


def deserialize_json(data: dict) -> CreateNetworkScopeRequest:
    out: CreateNetworkScopeRequest = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("AccessMode") is not None:
        import capo_networkmanager.types.network_scope_access_mode

        out["access_mode"] = (
            capo_networkmanager.types.network_scope_access_mode.deserialize_json(
                data["AccessMode"]
            )
        )
    else:
        import typing

        out["access_mode"] = typing.cast(
            "capo_networkmanager.types.network_scope_access_mode.NetworkScopeAccessMode",
            "",
        )
    if data.get("NetworkScopeRegions") is not None:
        import capo_networkmanager.types.network_scope_region_list

        out["network_scope_regions"] = (
            capo_networkmanager.types.network_scope_region_list.deserialize_json(
                data["NetworkScopeRegions"]
            )
        )
    else:
        out["network_scope_regions"] = []
    if data.get("Tags") is not None:
        import capo_networkmanager.types.tag_list

        out["tags"] = capo_networkmanager.types.tag_list.deserialize_json(data["Tags"])
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    return out
