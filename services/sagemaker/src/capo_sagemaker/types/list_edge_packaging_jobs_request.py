"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListEdgePackagingJobsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.edge_packaging_job_status
    import capo_sagemaker.types.list_edge_packaging_jobs_sort_by
    import capo_sagemaker.types.list_max_results
    import capo_sagemaker.types.name_contains
    import capo_sagemaker.types.next_token
    import capo_sagemaker.types.sort_order
    import capo_sagemaker.types.timestamp


class ListEdgePackagingJobsRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>The response from the last list when returning a list large enough to need tokening.</p>"""
    max_results: NotRequired["capo_sagemaker.types.list_max_results.ListMaxResults"]
    """<p>Maximum number of results to select.</p>"""
    creation_time_after: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>Select jobs where the job was created after specified time.</p>"""
    creation_time_before: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>Select jobs where the job was created before specified time.</p>"""
    last_modified_time_after: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>Select jobs where the job was updated after specified time.</p>"""
    last_modified_time_before: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>Select jobs where the job was updated before specified time.</p>"""
    name_contains: NotRequired["capo_sagemaker.types.name_contains.NameContains"]
    """<p>Filter for jobs containing this name in their packaging job name.</p>"""
    model_name_contains: NotRequired["capo_sagemaker.types.name_contains.NameContains"]
    """<p>Filter for jobs where the model name contains this string.</p>"""
    status_equals: NotRequired[
        "capo_sagemaker.types.edge_packaging_job_status.EdgePackagingJobStatus"
    ]
    """<p>The job status to filter for.</p>"""
    sort_by: NotRequired[
        "capo_sagemaker.types.list_edge_packaging_jobs_sort_by.ListEdgePackagingJobsSortBy"
    ]
    """<p>Use to specify what column to sort by.</p>"""
    sort_order: NotRequired["capo_sagemaker.types.sort_order.SortOrder"]
    """<p>What direction to sort by.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListEdgePackagingJobsRequest) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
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
    if "model_name_contains" in value:
        out["ModelNameContains"] = value["model_name_contains"]
    if "status_equals" in value:
        import capo_sagemaker.types.edge_packaging_job_status

        out["StatusEquals"] = (
            capo_sagemaker.types.edge_packaging_job_status._serialize_aws_json_1_1(
                value["status_equals"]
            )
        )
    if "sort_by" in value:
        import capo_sagemaker.types.list_edge_packaging_jobs_sort_by

        out["SortBy"] = (
            capo_sagemaker.types.list_edge_packaging_jobs_sort_by._serialize_aws_json_1_1(
                value["sort_by"]
            )
        )
    if "sort_order" in value:
        import capo_sagemaker.types.sort_order

        out["SortOrder"] = capo_sagemaker.types.sort_order._serialize_aws_json_1_1(
            value["sort_order"]
        )
    return out
