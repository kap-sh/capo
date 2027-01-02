"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListModelCardExportJobsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.entity_name
    import capo_sagemaker.types.integer
    import capo_sagemaker.types.max_results
    import capo_sagemaker.types.model_card_export_job_sort_by
    import capo_sagemaker.types.model_card_export_job_sort_order
    import capo_sagemaker.types.model_card_export_job_status
    import capo_sagemaker.types.next_token
    import capo_sagemaker.types.timestamp


class ListModelCardExportJobsRequest(TypedDict, closed=True):
    model_card_name: NotRequired["capo_sagemaker.types.entity_name.EntityName"]
    """<p>List export jobs for the model card with the specified name.</p>"""
    model_card_version: NotRequired["capo_sagemaker.types.integer.Integer"]
    """<p>List export jobs for the model card with the specified version.</p>"""
    creation_time_after: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>Only list model card export jobs that were created after the time specified.</p>"""
    creation_time_before: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>Only list model card export jobs that were created before the time specified.</p>"""
    model_card_export_job_name_contains: NotRequired[
        "capo_sagemaker.types.entity_name.EntityName"
    ]
    """<p>Only list model card export jobs with names that contain the specified string.</p>"""
    status_equals: NotRequired[
        "capo_sagemaker.types.model_card_export_job_status.ModelCardExportJobStatus"
    ]
    """<p>Only list model card export jobs with the specified status.</p>"""
    sort_by: NotRequired[
        "capo_sagemaker.types.model_card_export_job_sort_by.ModelCardExportJobSortBy"
    ]
    """<p>Sort model card export jobs by either name or creation time. Sorts by creation time by default.</p>"""
    sort_order: NotRequired[
        "capo_sagemaker.types.model_card_export_job_sort_order.ModelCardExportJobSortOrder"
    ]
    """<p>Sort model card export jobs by ascending or descending order.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the response to a previous <code>ListModelCardExportJobs</code> request was truncated, the response includes a <code>NextToken</code>. To retrieve the next set of model card export jobs, use the token in the next request.</p>"""
    max_results: NotRequired["capo_sagemaker.types.max_results.MaxResults"]
    """<p>The maximum number of model card export jobs to list.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListModelCardExportJobsRequest) -> dict:
    out: dict = {}
    if "model_card_name" in value:
        out["ModelCardName"] = value["model_card_name"]
    if "model_card_version" in value:
        out["ModelCardVersion"] = value["model_card_version"]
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
    if "model_card_export_job_name_contains" in value:
        out["ModelCardExportJobNameContains"] = value[
            "model_card_export_job_name_contains"
        ]
    if "status_equals" in value:
        import capo_sagemaker.types.model_card_export_job_status

        out["StatusEquals"] = (
            capo_sagemaker.types.model_card_export_job_status._serialize_aws_json_1_1(
                value["status_equals"]
            )
        )
    if "sort_by" in value:
        import capo_sagemaker.types.model_card_export_job_sort_by

        out["SortBy"] = (
            capo_sagemaker.types.model_card_export_job_sort_by._serialize_aws_json_1_1(
                value["sort_by"]
            )
        )
    if "sort_order" in value:
        import capo_sagemaker.types.model_card_export_job_sort_order

        out["SortOrder"] = (
            capo_sagemaker.types.model_card_export_job_sort_order._serialize_aws_json_1_1(
                value["sort_order"]
            )
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    return out
