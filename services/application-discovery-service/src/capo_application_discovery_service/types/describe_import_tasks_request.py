"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#DescribeImportTasksRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_discovery_service.types.describe_import_tasks_filter_list
    import capo_application_discovery_service.types.describe_import_tasks_max_results
    import capo_application_discovery_service.types.next_token


class DescribeImportTasksRequest(TypedDict, closed=True):
    filters: NotRequired[
        "capo_application_discovery_service.types.describe_import_tasks_filter_list.DescribeImportTasksFilterList"
    ]
    """<p>An array of name-value pairs that you provide to filter the results for the <code>DescribeImportTask</code> request to a specific subset of results. Currently, wildcard values aren't supported for filters.</p>"""
    max_results: NotRequired[
        "capo_application_discovery_service.types.describe_import_tasks_max_results.DescribeImportTasksMaxResults"
    ]
    """<p>The maximum number of results that you want this request to return, up to 100.</p>"""
    next_token: NotRequired[
        "capo_application_discovery_service.types.next_token.NextToken"
    ]
    """<p>The token to request a specific page of results.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeImportTasksRequest) -> dict:
    out: dict = {}
    if "filters" in value:
        import capo_application_discovery_service.types.describe_import_tasks_filter_list

        out["filters"] = (
            capo_application_discovery_service.types.describe_import_tasks_filter_list._serialize_aws_json_1_1(
                value["filters"]
            )
        )
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out
