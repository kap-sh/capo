"""Generated from Smithy shape ``com.amazonaws.proton#ListServiceInstancesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_proton.types.list_service_instances_filter_list
    import capo_proton.types.list_service_instances_sort_by
    import capo_proton.types.max_page_results
    import capo_proton.types.next_token
    import capo_proton.types.resource_name
    import capo_proton.types.sort_order


class ListServiceInstancesInput(TypedDict, closed=True):
    service_name: NotRequired["capo_proton.types.resource_name.ResourceName"]
    """<p>The name of the service that the service instance belongs to.</p>"""
    next_token: NotRequired["capo_proton.types.next_token.NextToken"]
    """<p>A token that indicates the location of the next service in the array of service instances, after the list of service instances that was previously requested.</p>"""
    max_results: NotRequired["capo_proton.types.max_page_results.MaxPageResults"]
    """<p>The maximum number of service instances to list.</p>"""
    filters: NotRequired[
        "capo_proton.types.list_service_instances_filter_list.ListServiceInstancesFilterList"
    ]
    """<p>An array of filtering criteria that scope down the result list. By default, all service instances in the Amazon Web Services account are returned.</p>"""
    sort_by: NotRequired[
        "capo_proton.types.list_service_instances_sort_by.ListServiceInstancesSortBy"
    ]
    """<p>The field that the result list is sorted by.</p> <p>When you choose to sort by <code>serviceName</code>, service instances within each service are sorted by service instance name.</p> <p>Default: <code>serviceName</code> </p>"""
    sort_order: NotRequired["capo_proton.types.sort_order.SortOrder"]
    """<p>Result list sort order.</p> <p>Default: <code>ASCENDING</code> </p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListServiceInstancesInput) -> dict:
    out: dict = {}
    if "service_name" in value:
        out["serviceName"] = value["service_name"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "filters" in value:
        import capo_proton.types.list_service_instances_filter_list

        out["filters"] = (
            capo_proton.types.list_service_instances_filter_list._serialize_aws_json_1_0(
                value["filters"]
            )
        )
    if "sort_by" in value:
        out["sortBy"] = value["sort_by"]
    if "sort_order" in value:
        out["sortOrder"] = value["sort_order"]
    return out
