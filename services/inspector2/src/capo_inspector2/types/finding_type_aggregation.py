"""Generated from Smithy shape ``com.amazonaws.inspector2#FindingTypeAggregation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.aggregation_finding_type
    import capo_inspector2.types.aggregation_resource_type
    import capo_inspector2.types.finding_type_sort_by
    import capo_inspector2.types.sort_order


class FindingTypeAggregation(TypedDict, closed=True):
    finding_type: NotRequired[
        "capo_inspector2.types.aggregation_finding_type.AggregationFindingType"
    ]
    """<p>The finding type to aggregate.</p>"""
    resource_type: NotRequired[
        "capo_inspector2.types.aggregation_resource_type.AggregationResourceType"
    ]
    """<p>The resource type to aggregate. For Google Cloud Platform (GCP) resources, the resource type is <code>compute.googleapis.com/Instance</code>, <code>cloudfunctions.googleapis.com/Function</code>, or <code>artifactregistry.googleapis.com/DockerImage</code>.</p>"""
    sort_order: NotRequired["capo_inspector2.types.sort_order.SortOrder"]
    """<p>The order to sort results by.</p>"""
    sort_by: NotRequired["capo_inspector2.types.finding_type_sort_by.FindingTypeSortBy"]
    """<p>The value to sort results by.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: FindingTypeAggregation) -> dict:
    out: dict = {}
    if "finding_type" in value:
        out["findingType"] = value["finding_type"]
    if "resource_type" in value:
        out["resourceType"] = value["resource_type"]
    if "sort_order" in value:
        out["sortOrder"] = value["sort_order"]
    if "sort_by" in value:
        out["sortBy"] = value["sort_by"]
    return out
