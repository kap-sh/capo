"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListInferenceGatewaysRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.global_inference_gateway_identifier
    import capo_sagemaker.types.global_inference_gateway_max_results
    import capo_sagemaker.types.global_inference_gateway_member_filters
    import capo_sagemaker.types.global_inference_gateway_next_token


class ListInferenceGatewaysRequest(TypedDict, closed=True):
    identifier: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_identifier.GlobalInferenceGatewayIdentifier"
    ]
    """<p>The name, Amazon Resource Name (ARN), or ID of the global inference gateway.</p>"""
    filters: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_member_filters.GlobalInferenceGatewayMemberFilters"
    ]
    """The filters to apply to the results. You can filter by `Status` and `ClusterArn`. Multiple filters are combined with a logical AND."""
    next_token: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_next_token.GlobalInferenceGatewayNextToken"
    ]
    """<p>If the result of the previous <code>ListInferenceGateways</code> request was truncated, the response includes a <code>NextToken</code>. To retrieve the next set of in-cluster inference gateways, use the token in the next request.</p>"""
    max_results: NotRequired[
        "capo_sagemaker.types.global_inference_gateway_max_results.GlobalInferenceGatewayMaxResults"
    ]
    """<p>The maximum number of in-cluster inference gateways to return in the response.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ListInferenceGatewaysRequest) -> dict:
    out: dict = {}
    if "identifier" in value:
        out["Identifier"] = value["identifier"]
    if "filters" in value:
        import capo_sagemaker.types.global_inference_gateway_member_filters

        out["Filters"] = (
            capo_sagemaker.types.global_inference_gateway_member_filters.serialize_aws_json_1_1(
                value["filters"]
            )
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    return out


def deserialize_aws_json_1_1(data: dict) -> ListInferenceGatewaysRequest:
    out: ListInferenceGatewaysRequest = {}  # type: ignore[typeddict-item]
    if data.get("Identifier") is not None:
        out["identifier"] = data["Identifier"]
    if data.get("Filters") is not None:
        import capo_sagemaker.types.global_inference_gateway_member_filters

        out["filters"] = (
            capo_sagemaker.types.global_inference_gateway_member_filters.deserialize_aws_json_1_1(
                data["Filters"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    return out
