"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#ListVpcEndpointsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearchserverless.types.vpc_endpoint_summaries


class ListVpcEndpointsResponse(TypedDict, closed=True):
    vpc_endpoint_summaries: NotRequired[
        "capo_opensearchserverless.types.vpc_endpoint_summaries.VpcEndpointSummaries"
    ]
    """<p>Details about each VPC endpoint, including the name and current status.</p>"""
    next_token: NotRequired["str"]
    """<p>When <code>nextToken</code> is returned, there are more results available. The value of <code>nextToken</code> is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListVpcEndpointsResponse:
    out: ListVpcEndpointsResponse = {}  # type: ignore[typeddict-item]
    if data.get("vpcEndpointSummaries") is not None:
        import capo_opensearchserverless.types.vpc_endpoint_summaries

        out["vpc_endpoint_summaries"] = (
            capo_opensearchserverless.types.vpc_endpoint_summaries._deserialize_aws_json_1_0(
                data["vpcEndpointSummaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
