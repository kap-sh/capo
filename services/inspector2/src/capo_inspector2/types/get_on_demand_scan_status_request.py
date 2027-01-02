"""Generated from Smithy shape ``com.amazonaws.inspector2#GetOnDemandScanStatusRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.on_demand_resource_type
    import capo_inspector2.types.resource_id
    import capo_inspector2.types.scan_id


class GetOnDemandScanStatusRequest(TypedDict, closed=True):
    resource_id: "capo_inspector2.types.resource_id.ResourceId"
    """<p>The ID of the resource whose on-demand scan status is being requested.</p>"""
    scan_id: "capo_inspector2.types.scan_id.ScanId"
    """<p>The unique identifier of the on-demand scan whose status is being requested.</p>"""
    resource_type: "capo_inspector2.types.on_demand_resource_type.OnDemandResourceType"
    """<p>The type of the resource whose on-demand scan status is being requested.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetOnDemandScanStatusRequest) -> dict:
    out: dict = {}
    out["resourceId"] = value["resource_id"]
    out["scanId"] = value["scan_id"]
    import capo_inspector2.types.on_demand_resource_type

    out["resourceType"] = capo_inspector2.types.on_demand_resource_type._serialize_json(
        value["resource_type"]
    )
    return out
