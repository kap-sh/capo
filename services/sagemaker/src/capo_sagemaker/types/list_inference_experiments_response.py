"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListInferenceExperimentsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.inference_experiment_list
    import capo_sagemaker.types.next_token


class ListInferenceExperimentsResponse(TypedDict, closed=True):
    inference_experiments: NotRequired[
        "capo_sagemaker.types.inference_experiment_list.InferenceExperimentList"
    ]
    """<p>List of inference experiments.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>The token to use when calling the next page of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListInferenceExperimentsResponse:
    out: ListInferenceExperimentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("InferenceExperiments") is not None:
        import capo_sagemaker.types.inference_experiment_list

        out["inference_experiments"] = (
            capo_sagemaker.types.inference_experiment_list._deserialize_aws_json_1_1(
                data["InferenceExperiments"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
