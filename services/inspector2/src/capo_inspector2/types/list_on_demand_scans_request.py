"""Generated from Smithy shape ``com.amazonaws.inspector2#ListOnDemandScansRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.on_demand_resource_type
    import capo_inspector2.types.on_demand_scan_next_token
    import capo_inspector2.types.resource_id


class ListOnDemandScansRequest(TypedDict, closed=True):
    resource_id: "capo_inspector2.types.resource_id.ResourceId"
    """<p>The ID of the resource whose on-demand scans are being listed.</p>"""
    resource_type: "capo_inspector2.types.on_demand_resource_type.OnDemandResourceType"
    """<p>The type of the resource whose on-demand scans are being listed.</p>"""
    max_results: NotRequired["int"]
    """<p>The maximum number of results to return in a single page of the response.</p>"""
    next_token: NotRequired[
        "capo_inspector2.types.on_demand_scan_next_token.OnDemandScanNextToken"
    ]
    """<p>A pagination token from a previous response used to retrieve the next page of results.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListOnDemandScansRequest) -> dict:
    out: dict = {}
    out["resourceId"] = value["resource_id"]
    import capo_inspector2.types.on_demand_resource_type

    out["resourceType"] = capo_inspector2.types.on_demand_resource_type._serialize_json(
        value["resource_type"]
    )
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out
