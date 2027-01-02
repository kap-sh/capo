"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListInferenceExperimentsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.inference_experiment_status
    import capo_sagemaker.types.inference_experiment_type
    import capo_sagemaker.types.max_results
    import capo_sagemaker.types.name_contains
    import capo_sagemaker.types.next_token
    import capo_sagemaker.types.sort_inference_experiments_by
    import capo_sagemaker.types.sort_order
    import capo_sagemaker.types.timestamp


class ListInferenceExperimentsRequest(TypedDict, closed=True):
    name_contains: NotRequired["capo_sagemaker.types.name_contains.NameContains"]
    """<p>Selects inference experiments whose names contain this name.</p>"""
    type: NotRequired[
        "capo_sagemaker.types.inference_experiment_type.InferenceExperimentType"
    ]
    """<p> Selects inference experiments of this type. For the possible types of inference experiments, see <a href="https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_CreateInferenceExperiment.html">CreateInferenceExperiment</a>. </p>"""
    status_equals: NotRequired[
        "capo_sagemaker.types.inference_experiment_status.InferenceExperimentStatus"
    ]
    """<p> Selects inference experiments which are in this status. For the possible statuses, see <a href="https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_DescribeInferenceExperiment.html">DescribeInferenceExperiment</a>. </p>"""
    creation_time_after: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>Selects inference experiments which were created after this timestamp.</p>"""
    creation_time_before: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>Selects inference experiments which were created before this timestamp.</p>"""
    last_modified_time_after: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>Selects inference experiments which were last modified after this timestamp.</p>"""
    last_modified_time_before: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>Selects inference experiments which were last modified before this timestamp.</p>"""
    sort_by: NotRequired[
        "capo_sagemaker.types.sort_inference_experiments_by.SortInferenceExperimentsBy"
    ]
    """<p>The column by which to sort the listed inference experiments.</p>"""
    sort_order: NotRequired["capo_sagemaker.types.sort_order.SortOrder"]
    """<p>The direction of sorting (ascending or descending).</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p> The response from the last list when returning a list large enough to need tokening. </p>"""
    max_results: NotRequired["capo_sagemaker.types.max_results.MaxResults"]
    """<p>The maximum number of results to select.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListInferenceExperimentsRequest) -> dict:
    out: dict = {}
    if "name_contains" in value:
        out["NameContains"] = value["name_contains"]
    if "type" in value:
        import capo_sagemaker.types.inference_experiment_type

        out["Type"] = (
            capo_sagemaker.types.inference_experiment_type._serialize_aws_json_1_1(
                value["type"]
            )
        )
    if "status_equals" in value:
        import capo_sagemaker.types.inference_experiment_status

        out["StatusEquals"] = (
            capo_sagemaker.types.inference_experiment_status._serialize_aws_json_1_1(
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
    if "sort_by" in value:
        import capo_sagemaker.types.sort_inference_experiments_by

        out["SortBy"] = (
            capo_sagemaker.types.sort_inference_experiments_by._serialize_aws_json_1_1(
                value["sort_by"]
            )
        )
    if "sort_order" in value:
        import capo_sagemaker.types.sort_order

        out["SortOrder"] = capo_sagemaker.types.sort_order._serialize_aws_json_1_1(
            value["sort_order"]
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    return out
