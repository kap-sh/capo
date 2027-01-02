"""Generated from Smithy shape ``com.amazonaws.quicksight#DescribeVPCConnectionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string
    import capo_quicksight.types.vpc_connection


class DescribeVPCConnectionResponse(TypedDict, closed=True):
    vpc_connection: NotRequired["capo_quicksight.types.vpc_connection.VPCConnection"]
    """<p>A response object that provides information for the specified VPC connection.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeVPCConnectionResponse:
    out: DescribeVPCConnectionResponse = {}  # type: ignore[typeddict-item]
    if data.get("VPCConnection") is not None:
        import capo_quicksight.types.vpc_connection

        out["vpc_connection"] = capo_quicksight.types.vpc_connection._deserialize_json(
            data["VPCConnection"]
        )
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    else:
        out["status"] = 0
    return out
