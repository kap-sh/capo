"""Generated from Smithy shape ``com.amazonaws.networkmanager#NetworkScope``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.date_time
    import capo_networkmanager.types.network_scope_access_mode
    import capo_networkmanager.types.network_scope_arn
    import capo_networkmanager.types.network_scope_id
    import capo_networkmanager.types.network_scope_region_list
    import capo_networkmanager.types.network_scope_state
    import capo_networkmanager.types.network_scope_state_reason
    import capo_networkmanager.types.resource_name


class NetworkScope(TypedDict, closed=True):
    network_scope_id: "capo_networkmanager.types.network_scope_id.NetworkScopeId"
    """<p>The ID of the network scope.</p>"""
    network_scope_arn: "capo_networkmanager.types.network_scope_arn.NetworkScopeArn"
    """<p>The Amazon Resource Name (ARN) of the network scope.</p>"""
    name: "capo_networkmanager.types.resource_name.ResourceName"
    """<p>The name of the network scope.</p>"""
    access_mode: (
        "capo_networkmanager.types.network_scope_access_mode.NetworkScopeAccessMode"
    )
    """<p>How the network scope admits principals. Each principal must be the ID of an AWS account that has the AWS Network Manager service-linked role. With <code>ACCOUNTS</code>, the account can be any AWS account. With <code>ORGANIZATIONS</code>, the account that owns the network scope must be the management account or a delegated administrator for AWS Network Manager in its organization, and each principal must be an active member account of that organization. A delegated administrator can't add the management account. You choose the access mode when you create the network scope, and you can't change it.</p>"""
    network_scope_regions: (
        "capo_networkmanager.types.network_scope_region_list.NetworkScopeRegionList"
    )
    """<p>The AWS Regions that the network scope covers.</p>"""
    state: "capo_networkmanager.types.network_scope_state.NetworkScopeState"
    """<p>The state of the network scope. The possible values are the following:</p> <ul> <li> <p> <code>PENDING</code>: The network scope is being created.</p> </li> <li> <p> <code>AVAILABLE</code>: The network scope is ready to use.</p> </li> <li> <p> <code>UPDATING</code>: A change to the Regions of the network scope is being applied.</p> </li> <li> <p> <code>DELETING</code>: The network scope is being deleted.</p> </li> <li> <p> <code>DELETED</code>: The network scope is deleted. <code>GetNetworkScope</code> and <code>ListNetworkScopes</code> return it for 2 hours.</p> </li> <li> <p> <code>FAILED</code>: A prerequisite that you must complete blocked the creation or the deletion of the network scope. The network scope isn't in use, <code>StateReason</code> describes what to complete, and deleting the network scope is the only way to leave this state. A change that's blocked by a prerequisite that you must complete leaves the network scope <code>AVAILABLE</code> with a <code>StateReason</code>. If a change fails for another reason, the network scope stays <code>UPDATING</code> while the change is retried.</p> </li> </ul>"""
    state_reason: NotRequired[
        "capo_networkmanager.types.network_scope_state_reason.NetworkScopeStateReason"
    ]
    """<p>The reason for the current state of the network scope. A <code>FAILED</code> network scope always has a reason. An <code>AVAILABLE</code> network scope has a reason when there's a prerequisite that you must complete. For an <code>AVAILABLE</code> network scope, the reason clears after you resolve the cause and the network scope is next checked. A <code>FAILED</code> network scope keeps its reason until you delete it.</p>"""
    created_at: "capo_networkmanager.types.date_time.DateTime"
    """<p>The date and time that the network scope was created.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: NetworkScope) -> dict:
    out: dict = {}
    out["NetworkScopeId"] = value["network_scope_id"]
    out["NetworkScopeArn"] = value["network_scope_arn"]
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
    import capo_networkmanager.types.network_scope_state

    out["State"] = capo_networkmanager.types.network_scope_state.serialize_json(
        value["state"]
    )
    if "state_reason" in value:
        import capo_networkmanager.types.network_scope_state_reason

        out["StateReason"] = (
            capo_networkmanager.types.network_scope_state_reason.serialize_json(
                value["state_reason"]
            )
        )
    import capo_networkmanager.types.date_time

    out["CreatedAt"] = capo_networkmanager.types.date_time.serialize_json(
        value["created_at"]
    )
    return out


def deserialize_json(data: dict) -> NetworkScope:
    out: NetworkScope = {}  # type: ignore[typeddict-item]
    if data.get("NetworkScopeId") is not None:
        out["network_scope_id"] = data["NetworkScopeId"]
    else:
        out["network_scope_id"] = ""
    if data.get("NetworkScopeArn") is not None:
        out["network_scope_arn"] = data["NetworkScopeArn"]
    else:
        out["network_scope_arn"] = ""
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
    if data.get("State") is not None:
        import capo_networkmanager.types.network_scope_state

        out["state"] = capo_networkmanager.types.network_scope_state.deserialize_json(
            data["State"]
        )
    else:
        import typing

        out["state"] = typing.cast(
            "capo_networkmanager.types.network_scope_state.NetworkScopeState", ""
        )
    if data.get("StateReason") is not None:
        import capo_networkmanager.types.network_scope_state_reason

        out["state_reason"] = (
            capo_networkmanager.types.network_scope_state_reason.deserialize_json(
                data["StateReason"]
            )
        )
    if data.get("CreatedAt") is not None:
        import capo_networkmanager.types.date_time

        out["created_at"] = capo_networkmanager.types.date_time.deserialize_json(
            data["CreatedAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out
