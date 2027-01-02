"""Generated from Smithy shape ``com.amazonaws.inspector2#ListCisScanResultsAggregatedByTargetResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.cis_scan_arn
    import capo_inspector2.types.cis_scan_results_aggregated_by_target_resource_filter_criteria
    import capo_inspector2.types.cis_scan_results_aggregated_by_target_resource_sort_by
    import capo_inspector2.types.cis_scan_results_max_results
    import capo_inspector2.types.cis_sort_order
    import capo_inspector2.types.next_token


class ListCisScanResultsAggregatedByTargetResourceRequest(TypedDict, closed=True):
    scan_arn: "capo_inspector2.types.cis_scan_arn.CisScanArn"
    """<p>The scan ARN.</p>"""
    filter_criteria: NotRequired[
        "capo_inspector2.types.cis_scan_results_aggregated_by_target_resource_filter_criteria.CisScanResultsAggregatedByTargetResourceFilterCriteria"
    ]
    """<p>The filter criteria.</p>"""
    sort_by: NotRequired[
        "capo_inspector2.types.cis_scan_results_aggregated_by_target_resource_sort_by.CisScanResultsAggregatedByTargetResourceSortBy"
    ]
    """<p>The sort by order.</p>"""
    sort_order: NotRequired["capo_inspector2.types.cis_sort_order.CisSortOrder"]
    """<p>The sort order.</p>"""
    next_token: NotRequired["capo_inspector2.types.next_token.NextToken"]
    """<p>The pagination token from a previous request that's used to retrieve the next page of results.</p>"""
    max_results: NotRequired[
        "capo_inspector2.types.cis_scan_results_max_results.CisScanResultsMaxResults"
    ]
    """<p>The maximum number of scan results aggregated by a target resource to be returned in a single page of results.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListCisScanResultsAggregatedByTargetResourceRequest) -> dict:
    out: dict = {}
    out["scanArn"] = value["scan_arn"]
    if "filter_criteria" in value:
        import capo_inspector2.types.cis_scan_results_aggregated_by_target_resource_filter_criteria

        out["filterCriteria"] = (
            capo_inspector2.types.cis_scan_results_aggregated_by_target_resource_filter_criteria._serialize_json(
                value["filter_criteria"]
            )
        )
    if "sort_by" in value:
        import capo_inspector2.types.cis_scan_results_aggregated_by_target_resource_sort_by

        out["sortBy"] = (
            capo_inspector2.types.cis_scan_results_aggregated_by_target_resource_sort_by._serialize_json(
                value["sort_by"]
            )
        )
    if "sort_order" in value:
        import capo_inspector2.types.cis_sort_order

        out["sortOrder"] = capo_inspector2.types.cis_sort_order._serialize_json(
            value["sort_order"]
        )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    return out
