"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListAIRecommendationJobsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.ai_recommendation_job_status
    import capo_sagemaker.types.list_ai_recommendation_jobs_sort_by
    import capo_sagemaker.types.max_results
    import capo_sagemaker.types.name_contains
    import capo_sagemaker.types.next_token
    import capo_sagemaker.types.sort_order
    import capo_sagemaker.types.timestamp


class ListAIRecommendationJobsRequest(TypedDict, closed=True):
    max_results: NotRequired["capo_sagemaker.types.max_results.MaxResults"]
    """<p>The maximum number of recommendation jobs to return in the response.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the previous call to <code>ListAIRecommendationJobs</code> didn't return the full set of jobs, the call returns a token for getting the next set.</p>"""
    name_contains: NotRequired["capo_sagemaker.types.name_contains.NameContains"]
    """<p>A string in the job name. This filter returns only jobs whose name contains the specified string.</p>"""
    status_equals: NotRequired[
        "capo_sagemaker.types.ai_recommendation_job_status.AIRecommendationJobStatus"
    ]
    """<p>A filter that returns only recommendation jobs with the specified status.</p>"""
    creation_time_after: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>A filter that returns only jobs created after the specified time.</p>"""
    creation_time_before: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>A filter that returns only jobs created before the specified time.</p>"""
    sort_by: NotRequired[
        "capo_sagemaker.types.list_ai_recommendation_jobs_sort_by.ListAIRecommendationJobsSortBy"
    ]
    """<p>The field to sort results by. The default is <code>CreationTime</code>.</p>"""
    sort_order: NotRequired["capo_sagemaker.types.sort_order.SortOrder"]
    """<p>The sort order for results. The default is <code>Descending</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListAIRecommendationJobsRequest) -> dict:
    out: dict = {}
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "name_contains" in value:
        out["NameContains"] = value["name_contains"]
    if "status_equals" in value:
        import capo_sagemaker.types.ai_recommendation_job_status

        out["StatusEquals"] = (
            capo_sagemaker.types.ai_recommendation_job_status._serialize_aws_json_1_1(
                value["status_equals"]
            )
        )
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
    if "sort_by" in value:
        import capo_sagemaker.types.list_ai_recommendation_jobs_sort_by

        out["SortBy"] = (
            capo_sagemaker.types.list_ai_recommendation_jobs_sort_by._serialize_aws_json_1_1(
                value["sort_by"]
            )
        )
    if "sort_order" in value:
        import capo_sagemaker.types.sort_order

        out["SortOrder"] = capo_sagemaker.types.sort_order._serialize_aws_json_1_1(
            value["sort_order"]
        )
    return out
