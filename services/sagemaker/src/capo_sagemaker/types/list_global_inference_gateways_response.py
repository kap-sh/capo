"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListGlobalInferenceGatewaysResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.global_inference_gateway_next_token
    import capo_sagemaker.types.global_inference_gateway_summaries


class ListGlobalInferenceGatewaysResponse(TypedDict, closed=True):
    global_inference_gateway_summaries: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_summaries.GlobalInferenceGatewaySummaries"
    ]
    """<p>The summaries of the global inference gateways.</p>"""
    next_token: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_next_token.GlobalInferenceGatewayNextToken"
    ]
    """<p>If the result of the previous <code>ListGlobalInferenceGateways</code> request was truncated, the response includes a <code>NextToken</code>. To retrieve the next set of global inference gateways, use the token in the next request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListGlobalInferenceGatewaysResponse:
    out: ListGlobalInferenceGatewaysResponse = {}  # type: ignore[typeddict-item]
    if data.get("GlobalInferenceGatewaySummaries") is not None:
        import capo_sagemaker.types.global_inference_gateway_summaries

        out["global_inference_gateway_summaries"] = (
            capo_sagemaker.types.global_inference_gateway_summaries._deserialize_aws_json_1_1(
                data["GlobalInferenceGatewaySummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
