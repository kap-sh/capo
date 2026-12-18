"""Generated from Smithy shape ``com.amazonaws.deadline#ListFleetsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.farm_id
    import capo_deadline.types.fleet_status
    import capo_deadline.types.identity_center_principal_id
    import capo_deadline.types.max_results
    import capo_deadline.types.next_token
    import capo_deadline.types.resource_name


class ListFleetsRequest(TypedDict, closed=True):
    farm_id: "capo_deadline.types.farm_id.FarmId"
    """The farm ID of the fleets."""
    next_token: NotRequired["capo_deadline.types.next_token.NextToken"]
    """The token for the next set of results, or <code>null</code> to start from the beginning."""
    max_results: NotRequired["capo_deadline.types.max_results.MaxResults"]
    """The maximum number of results to return. Use this parameter with <code>NextToken</code> to get results as a set of sequential pages."""
    principal_id: NotRequired[
        "capo_deadline.types.identity_center_principal_id.IdentityCenterPrincipalId"
    ]
    """The principal ID of the members to include in the fleet."""
    display_name: NotRequired["capo_deadline.types.resource_name.ResourceName"]
    """<p>The display names of a list of fleets.</p> <important> <p>This field can store any content. Escape or encode this content before displaying it on a webpage or any other system that might interpret the content of this field.</p> </important>"""
    status: NotRequired["capo_deadline.types.fleet_status.FleetStatus"]
    """The status of the fleet."""


# --- restJson1 ser/de ---
def serialize_json(value: ListFleetsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListFleetsRequest:
    out: ListFleetsRequest = {}  # type: ignore[typeddict-item]
    if data.get("farmId") is not None:
        out["farm_id"] = data["farmId"]
    else:
        out["farm_id"] = ""
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("principalId") is not None:
        out["principal_id"] = data["principalId"]
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    if data.get("status") is not None:
        import capo_deadline.types.fleet_status

        out["status"] = capo_deadline.types.fleet_status.deserialize_json(
            data["status"]
        )
    return out
