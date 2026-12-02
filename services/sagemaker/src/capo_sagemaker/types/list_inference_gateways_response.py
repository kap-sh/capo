"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListInferenceGatewaysResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.global_inference_gateway_member_summaries
    import capo_sagemaker.types.global_inference_gateway_next_token


class ListInferenceGatewaysResponse(TypedDict, closed=True):
    inference_gateway_summaries: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_member_summaries.GlobalInferenceGatewayMemberSummaries"
    ]
    """The summaries of the in-cluster inference gateways, in the order that they were added."""
    next_token: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_next_token.GlobalInferenceGatewayNextToken"
    ]
    """<p>If the result of the previous <code>ListInferenceGateways</code> request was truncated, the response includes a <code>NextToken</code>. To retrieve the next set of in-cluster inference gateways, use the token in the next request.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ListInferenceGatewaysResponse) -> dict:
    out: dict = {}
    if "inference_gateway_summaries" in value:
        import capo_sagemaker.types.global_inference_gateway_member_summaries

        out["InferenceGatewaySummaries"] = (
            capo_sagemaker.types.global_inference_gateway_member_summaries.serialize_aws_json_1_1(
                value["inference_gateway_summaries"]
            )
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_1(data: dict) -> ListInferenceGatewaysResponse:
    out: ListInferenceGatewaysResponse = {}  # type: ignore[typeddict-item]
    if data.get("InferenceGatewaySummaries") is not None:
        import capo_sagemaker.types.global_inference_gateway_member_summaries

        out["inference_gateway_summaries"] = (
            capo_sagemaker.types.global_inference_gateway_member_summaries.deserialize_aws_json_1_1(
                data["InferenceGatewaySummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
