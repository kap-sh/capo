"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListModelsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.model_summary_list
    import capo_sagemaker.types.pagination_token


class ListModelsOutput(TypedDict, closed=True):
    models: NotRequired["capo_sagemaker.types.model_summary_list.ModelSummaryList"]
    """<p>An array of <code>ModelSummary</code> objects, each of which lists a model.</p>"""
    next_token: NotRequired["capo_sagemaker.types.pagination_token.PaginationToken"]
    """<p> If the response is truncated, SageMaker returns this token. To retrieve the next set of models, use it in the subsequent request. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListModelsOutput:
    out: ListModelsOutput = {}  # type: ignore[typeddict-item]
    if data.get("Models") is not None:
        import capo_sagemaker.types.model_summary_list

        out["models"] = (
            capo_sagemaker.types.model_summary_list._deserialize_aws_json_1_1(
                data["Models"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
