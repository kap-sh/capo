"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListOptimizationJobsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.creation_time
    import capo_sagemaker.types.last_modified_time
    import capo_sagemaker.types.list_optimization_jobs_sort_by
    import capo_sagemaker.types.max_results
    import capo_sagemaker.types.name_contains
    import capo_sagemaker.types.next_token
    import capo_sagemaker.types.optimization_job_status
    import capo_sagemaker.types.sort_order


class ListOptimizationJobsRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>A token that you use to get the next set of results following a truncated response. If the response to the previous request was truncated, that response provides the value for this token.</p>"""
    max_results: NotRequired["capo_sagemaker.types.max_results.MaxResults"]
    """<p>The maximum number of optimization jobs to return in the response. The default is 50.</p>"""
    creation_time_after: NotRequired["capo_sagemaker.types.creation_time.CreationTime"]
    """<p>Filters the results to only those optimization jobs that were created after the specified time.</p>"""
    creation_time_before: NotRequired["capo_sagemaker.types.creation_time.CreationTime"]
    """<p>Filters the results to only those optimization jobs that were created before the specified time.</p>"""
    last_modified_time_after: NotRequired[
        "capo_sagemaker.types.last_modified_time.LastModifiedTime"
    ]
    """<p>Filters the results to only those optimization jobs that were updated after the specified time.</p>"""
    last_modified_time_before: NotRequired[
        "capo_sagemaker.types.last_modified_time.LastModifiedTime"
    ]
    """<p>Filters the results to only those optimization jobs that were updated before the specified time.</p>"""
    optimization_contains: NotRequired[
        "capo_sagemaker.types.name_contains.NameContains"
    ]
    """<p>Filters the results to only those optimization jobs that apply the specified optimization techniques. You can specify either <code>Quantization</code> or <code>Compilation</code>.</p>"""
    name_contains: NotRequired["capo_sagemaker.types.name_contains.NameContains"]
    """<p>Filters the results to only those optimization jobs with a name that contains the specified string.</p>"""
    status_equals: NotRequired[
        "capo_sagemaker.types.optimization_job_status.OptimizationJobStatus"
    ]
    """<p>Filters the results to only those optimization jobs with the specified status.</p>"""
    sort_by: NotRequired[
        "capo_sagemaker.types.list_optimization_jobs_sort_by.ListOptimizationJobsSortBy"
    ]
    """<p>The field by which to sort the optimization jobs in the response. The default is <code>CreationTime</code> </p>"""
    sort_order: NotRequired["capo_sagemaker.types.sort_order.SortOrder"]
    """<p>The sort order for results. The default is <code>Ascending</code> </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListOptimizationJobsRequest) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "creation_time_after" in value:
        import capo_sagemaker.types.creation_time

        out["CreationTimeAfter"] = (
            capo_sagemaker.types.creation_time._serialize_aws_json_1_1(
                value["creation_time_after"]
            )
        )
    if "creation_time_before" in value:
        import capo_sagemaker.types.creation_time

        out["CreationTimeBefore"] = (
            capo_sagemaker.types.creation_time._serialize_aws_json_1_1(
                value["creation_time_before"]
            )
        )
    if "last_modified_time_after" in value:
        import capo_sagemaker.types.last_modified_time

        out["LastModifiedTimeAfter"] = (
            capo_sagemaker.types.last_modified_time._serialize_aws_json_1_1(
                value["last_modified_time_after"]
            )
        )
    if "last_modified_time_before" in value:
        import capo_sagemaker.types.last_modified_time

        out["LastModifiedTimeBefore"] = (
            capo_sagemaker.types.last_modified_time._serialize_aws_json_1_1(
                value["last_modified_time_before"]
            )
        )
    if "optimization_contains" in value:
        out["OptimizationContains"] = value["optimization_contains"]
    if "name_contains" in value:
        out["NameContains"] = value["name_contains"]
    if "status_equals" in value:
        import capo_sagemaker.types.optimization_job_status

        out["StatusEquals"] = (
            capo_sagemaker.types.optimization_job_status._serialize_aws_json_1_1(
                value["status_equals"]
            )
        )
    if "sort_by" in value:
        import capo_sagemaker.types.list_optimization_jobs_sort_by

        out["SortBy"] = (
            capo_sagemaker.types.list_optimization_jobs_sort_by._serialize_aws_json_1_1(
                value["sort_by"]
            )
        )
    if "sort_order" in value:
        import capo_sagemaker.types.sort_order

        out["SortOrder"] = capo_sagemaker.types.sort_order._serialize_aws_json_1_1(
            value["sort_order"]
        )
    return out
