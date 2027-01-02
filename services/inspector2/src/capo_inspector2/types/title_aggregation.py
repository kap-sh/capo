"""Generated from Smithy shape ``com.amazonaws.inspector2#TitleAggregation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.aggregation_finding_type
    import capo_inspector2.types.aggregation_resource_type
    import capo_inspector2.types.sort_order
    import capo_inspector2.types.string_filter_list
    import capo_inspector2.types.title_sort_by


class TitleAggregation(TypedDict, closed=True):
    titles: NotRequired["capo_inspector2.types.string_filter_list.StringFilterList"]
    """<p>The finding titles to aggregate on.</p>"""
    vulnerability_ids: NotRequired[
        "capo_inspector2.types.string_filter_list.StringFilterList"
    ]
    """<p>The vulnerability IDs of the findings.</p>"""
    resource_type: NotRequired[
        "capo_inspector2.types.aggregation_resource_type.AggregationResourceType"
    ]
    """<p>The resource type to aggregate on. For Google Cloud Platform (GCP) resources, the resource type is <code>compute.googleapis.com/Instance</code>, <code>cloudfunctions.googleapis.com/Function</code>, or <code>artifactregistry.googleapis.com/DockerImage</code>.</p>"""
    finding_type: NotRequired[
        "capo_inspector2.types.aggregation_finding_type.AggregationFindingType"
    ]
    """<p>The type of finding to aggregate on.</p>"""
    sort_order: NotRequired["capo_inspector2.types.sort_order.SortOrder"]
    """<p>The order to sort results by.</p>"""
    sort_by: NotRequired["capo_inspector2.types.title_sort_by.TitleSortBy"]
    """<p>The value to sort results by.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TitleAggregation) -> dict:
    out: dict = {}
    if "titles" in value:
        import capo_inspector2.types.string_filter_list

        out["titles"] = capo_inspector2.types.string_filter_list._serialize_json(
            value["titles"]
        )
    if "vulnerability_ids" in value:
        import capo_inspector2.types.string_filter_list

        out["vulnerabilityIds"] = (
            capo_inspector2.types.string_filter_list._serialize_json(
                value["vulnerability_ids"]
            )
        )
    if "resource_type" in value:
        out["resourceType"] = value["resource_type"]
    if "finding_type" in value:
        out["findingType"] = value["finding_type"]
    if "sort_order" in value:
        out["sortOrder"] = value["sort_order"]
    if "sort_by" in value:
        out["sortBy"] = value["sort_by"]
    return out
