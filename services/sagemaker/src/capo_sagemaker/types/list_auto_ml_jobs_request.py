"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListAutoMLJobsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.auto_ml_job_status
    import capo_sagemaker.types.auto_ml_max_results
    import capo_sagemaker.types.auto_ml_name_contains
    import capo_sagemaker.types.auto_ml_sort_by
    import capo_sagemaker.types.auto_ml_sort_order
    import capo_sagemaker.types.next_token
    import capo_sagemaker.types.timestamp


class ListAutoMLJobsRequest(TypedDict, closed=True):
    creation_time_after: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>Request a list of jobs, using a filter for time.</p>"""
    creation_time_before: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>Request a list of jobs, using a filter for time.</p>"""
    last_modified_time_after: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>Request a list of jobs, using a filter for time.</p>"""
    last_modified_time_before: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>Request a list of jobs, using a filter for time.</p>"""
    name_contains: NotRequired[
        "capo_sagemaker.types.auto_ml_name_contains.AutoMLNameContains"
    ]
    """<p>Request a list of jobs, using a search filter for name.</p>"""
    status_equals: NotRequired[
        "capo_sagemaker.types.auto_ml_job_status.AutoMLJobStatus"
    ]
    """<p>Request a list of jobs, using a filter for status.</p>"""
    sort_order: NotRequired["capo_sagemaker.types.auto_ml_sort_order.AutoMLSortOrder"]
    """<p>The sort order for the results. The default is <code>Descending</code>.</p>"""
    sort_by: NotRequired["capo_sagemaker.types.auto_ml_sort_by.AutoMLSortBy"]
    """<p>The parameter by which to sort the results. The default is <code>Name</code>.</p>"""
    max_results: NotRequired[
        "capo_sagemaker.types.auto_ml_max_results.AutoMLMaxResults"
    ]
    """<p>Request a list of jobs up to a specified limit.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the previous response was truncated, you receive this token. Use it in your next request to receive the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListAutoMLJobsRequest) -> dict:
    out: dict = {}
    if "creation_time_after" in value:
        import capo_sagemaker.types.timestamp

        out["CreationTimeAfter"] = (
            capo_sagemaker.types.timestamp._serialize_aws_json_1_1(
                value["creation_time_after"]
            )
        )
    if "creation_time_before" in value:
        import capo_sagemaker.types.timestamp

        out["CreationTimeBefore"] = (
            capo_sagemaker.types.timestamp._serialize_aws_json_1_1(
                value["creation_time_before"]
            )
        )
    if "last_modified_time_after" in value:
        import capo_sagemaker.types.timestamp

        out["LastModifiedTimeAfter"] = (
            capo_sagemaker.types.timestamp._serialize_aws_json_1_1(
                value["last_modified_time_after"]
            )
        )
    if "last_modified_time_before" in value:
        import capo_sagemaker.types.timestamp

        out["LastModifiedTimeBefore"] = (
            capo_sagemaker.types.timestamp._serialize_aws_json_1_1(
                value["last_modified_time_before"]
            )
        )
    if "name_contains" in value:
        out["NameContains"] = value["name_contains"]
    if "status_equals" in value:
        import capo_sagemaker.types.auto_ml_job_status

        out["StatusEquals"] = (
            capo_sagemaker.types.auto_ml_job_status._serialize_aws_json_1_1(
                value["status_equals"]
            )
        )
    if "sort_order" in value:
        import capo_sagemaker.types.auto_ml_sort_order

        out["SortOrder"] = (
            capo_sagemaker.types.auto_ml_sort_order._serialize_aws_json_1_1(
                value["sort_order"]
            )
        )
    if "sort_by" in value:
        import capo_sagemaker.types.auto_ml_sort_by

        out["SortBy"] = capo_sagemaker.types.auto_ml_sort_by._serialize_aws_json_1_1(
            value["sort_by"]
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
