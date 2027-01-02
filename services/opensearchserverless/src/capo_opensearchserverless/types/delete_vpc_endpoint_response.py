"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#DeleteVpcEndpointResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearchserverless.types.delete_vpc_endpoint_detail


class DeleteVpcEndpointResponse(TypedDict, closed=True):
    delete_vpc_endpoint_detail: NotRequired[
        "capo_opensearchserverless.types.delete_vpc_endpoint_detail.DeleteVpcEndpointDetail"
    ]
    """<p>Details about the deleted endpoint.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DeleteVpcEndpointResponse:
    out: DeleteVpcEndpointResponse = {}  # type: ignore[typeddict-item]
    if data.get("deleteVpcEndpointDetail") is not None:
        import capo_opensearchserverless.types.delete_vpc_endpoint_detail

        out["delete_vpc_endpoint_detail"] = (
            capo_opensearchserverless.types.delete_vpc_endpoint_detail._deserialize_aws_json_1_0(
                data["deleteVpcEndpointDetail"]
            )
        )
    return out
