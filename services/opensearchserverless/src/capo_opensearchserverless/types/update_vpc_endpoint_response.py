"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#UpdateVpcEndpointResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearchserverless.types.update_vpc_endpoint_detail


class UpdateVpcEndpointResponse(TypedDict, closed=True):
    update_vpc_endpoint_detail: NotRequired[
        "capo_opensearchserverless.types.update_vpc_endpoint_detail.UpdateVpcEndpointDetail"
    ]
    """<p>Details about the updated VPC endpoint.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> UpdateVpcEndpointResponse:
    out: UpdateVpcEndpointResponse = {}  # type: ignore[typeddict-item]
    if data.get("UpdateVpcEndpointDetail") is not None:
        import capo_opensearchserverless.types.update_vpc_endpoint_detail

        out["update_vpc_endpoint_detail"] = (
            capo_opensearchserverless.types.update_vpc_endpoint_detail._deserialize_aws_json_1_0(
                data["UpdateVpcEndpointDetail"]
            )
        )
    return out
