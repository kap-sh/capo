"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListCandidatesForAutoMLJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.auto_ml_job_name
    import capo_sagemaker.types.auto_ml_max_results_for_trials
    import capo_sagemaker.types.auto_ml_sort_order
    import capo_sagemaker.types.candidate_name
    import capo_sagemaker.types.candidate_sort_by
    import capo_sagemaker.types.candidate_status
    import capo_sagemaker.types.next_token


class ListCandidatesForAutoMLJobRequest(TypedDict, closed=True):
    auto_ml_job_name: NotRequired["capo_sagemaker.types.auto_ml_job_name.AutoMLJobName"]
    """<p>List the candidates created for the job by providing the job's name.</p>"""
    status_equals: NotRequired["capo_sagemaker.types.candidate_status.CandidateStatus"]
    """<p>List the candidates for the job and filter by status.</p>"""
    candidate_name_equals: NotRequired[
        "capo_sagemaker.types.candidate_name.CandidateName"
    ]
    """<p>List the candidates for the job and filter by candidate name.</p>"""
    sort_order: NotRequired["capo_sagemaker.types.auto_ml_sort_order.AutoMLSortOrder"]
    """<p>The sort order for the results. The default is <code>Ascending</code>.</p>"""
    sort_by: NotRequired["capo_sagemaker.types.candidate_sort_by.CandidateSortBy"]
    """<p>The parameter by which to sort the results. The default is <code>Descending</code>.</p>"""
    max_results: NotRequired[
        "capo_sagemaker.types.auto_ml_max_results_for_trials.AutoMLMaxResultsForTrials"
    ]
    """<p>List the job's candidates up to a specified limit.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the previous response was truncated, you receive this token. Use it in your next request to receive the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListCandidatesForAutoMLJobRequest) -> dict:
    out: dict = {}
    if "auto_ml_job_name" in value:
        out["AutoMLJobName"] = value["auto_ml_job_name"]
    if "status_equals" in value:
        import capo_sagemaker.types.candidate_status

        out["StatusEquals"] = (
            capo_sagemaker.types.candidate_status._serialize_aws_json_1_1(
                value["status_equals"]
            )
        )
    if "candidate_name_equals" in value:
        out["CandidateNameEquals"] = value["candidate_name_equals"]
    if "sort_order" in value:
        import capo_sagemaker.types.auto_ml_sort_order

        out["SortOrder"] = (
            capo_sagemaker.types.auto_ml_sort_order._serialize_aws_json_1_1(
                value["sort_order"]
            )
        )
    if "sort_by" in value:
        import capo_sagemaker.types.candidate_sort_by

        out["SortBy"] = capo_sagemaker.types.candidate_sort_by._serialize_aws_json_1_1(
            value["sort_by"]
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
