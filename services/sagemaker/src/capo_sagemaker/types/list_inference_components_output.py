"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListInferenceComponentsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.inference_component_summary_list
    import capo_sagemaker.types.pagination_token


class ListInferenceComponentsOutput(TypedDict, closed=True):
    inference_components: NotRequired[
        "capo_sagemaker.types.inference_component_summary_list.InferenceComponentSummaryList"
    ]
    """<p>A list of inference components and their properties that matches any of the filters you specified in the request.</p>"""
    next_token: NotRequired["capo_sagemaker.types.pagination_token.PaginationToken"]
    """<p>The token to use in a subsequent request to get the next set of results following a truncated response.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListInferenceComponentsOutput:
    out: ListInferenceComponentsOutput = {}  # type: ignore[typeddict-item]
    if data.get("InferenceComponents") is not None:
        import capo_sagemaker.types.inference_component_summary_list

        out["inference_components"] = (
            capo_sagemaker.types.inference_component_summary_list._deserialize_aws_json_1_1(
                data["InferenceComponents"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
