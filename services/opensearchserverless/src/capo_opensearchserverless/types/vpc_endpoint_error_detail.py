"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#VpcEndpointErrorDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearchserverless.types.vpc_endpoint_id


class VpcEndpointErrorDetail(TypedDict, closed=True):
    id: NotRequired["capo_opensearchserverless.types.vpc_endpoint_id.VpcEndpointId"]
    """<p>The unique identifier of the VPC endpoint.</p>"""
    error_message: NotRequired["str"]
    """<p>An error message describing the reason for the failure.</p>"""
    error_code: NotRequired["str"]
    """<p>The error code for the failed request.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> VpcEndpointErrorDetail:
    out: VpcEndpointErrorDetail = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("errorMessage") is not None:
        out["error_message"] = data["errorMessage"]
    if data.get("errorCode") is not None:
        out["error_code"] = data["errorCode"]
    return out
