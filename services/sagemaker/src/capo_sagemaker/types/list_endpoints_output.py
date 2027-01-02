"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListEndpointsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.endpoint_summary_list
    import capo_sagemaker.types.pagination_token


class ListEndpointsOutput(TypedDict, closed=True):
    endpoints: NotRequired[
        "capo_sagemaker.types.endpoint_summary_list.EndpointSummaryList"
    ]
    """<p> An array or endpoint objects. </p>"""
    next_token: NotRequired["capo_sagemaker.types.pagination_token.PaginationToken"]
    """<p> If the response is truncated, SageMaker returns this token. To retrieve the next set of training jobs, use it in the subsequent request. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListEndpointsOutput:
    out: ListEndpointsOutput = {}  # type: ignore[typeddict-item]
    if data.get("Endpoints") is not None:
        import capo_sagemaker.types.endpoint_summary_list

        out["endpoints"] = (
            capo_sagemaker.types.endpoint_summary_list._deserialize_aws_json_1_1(
                data["Endpoints"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
