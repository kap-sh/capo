"""Generated from Smithy shape ``com.amazonaws.inspector2#ListCisScanConfigurationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.cis_scan_configurations_sort_by
    import capo_inspector2.types.cis_sort_order
    import capo_inspector2.types.list_cis_scan_configurations_filter_criteria
    import capo_inspector2.types.list_cis_scan_configurations_max_results
    import capo_inspector2.types.next_token


class ListCisScanConfigurationsRequest(TypedDict, closed=True):
    filter_criteria: NotRequired[
        "capo_inspector2.types.list_cis_scan_configurations_filter_criteria.ListCisScanConfigurationsFilterCriteria"
    ]
    """<p>The CIS scan configuration filter criteria.</p>"""
    sort_by: NotRequired[
        "capo_inspector2.types.cis_scan_configurations_sort_by.CisScanConfigurationsSortBy"
    ]
    """<p>The CIS scan configuration sort by order.</p>"""
    sort_order: NotRequired["capo_inspector2.types.cis_sort_order.CisSortOrder"]
    """<p>The CIS scan configuration sort order order.</p>"""
    next_token: NotRequired["capo_inspector2.types.next_token.NextToken"]
    """<p>The pagination token from a previous request that's used to retrieve the next page of results.</p>"""
    max_results: NotRequired[
        "capo_inspector2.types.list_cis_scan_configurations_max_results.ListCisScanConfigurationsMaxResults"
    ]
    """<p>The maximum number of CIS scan configurations to be returned in a single page of results.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListCisScanConfigurationsRequest) -> dict:
    out: dict = {}
    if "filter_criteria" in value:
        import capo_inspector2.types.list_cis_scan_configurations_filter_criteria

        out["filterCriteria"] = (
            capo_inspector2.types.list_cis_scan_configurations_filter_criteria._serialize_json(
                value["filter_criteria"]
            )
        )
    if "sort_by" in value:
        import capo_inspector2.types.cis_scan_configurations_sort_by

        out["sortBy"] = (
            capo_inspector2.types.cis_scan_configurations_sort_by._serialize_json(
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
