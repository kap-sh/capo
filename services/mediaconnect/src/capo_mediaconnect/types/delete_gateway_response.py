"""Generated from Smithy shape ``com.amazonaws.mediaconnect#DeleteGatewayResponse``."""

from typing_extensions import NotRequired, TypedDict


class DeleteGatewayResponse(TypedDict, closed=True):
    gateway_arn: NotRequired["str"]
    """<p> The ARN of the gateway that was deleted.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteGatewayResponse:
    out: DeleteGatewayResponse = {}  # type: ignore[typeddict-item]
    if data.get("gatewayArn") is not None:
        out["gateway_arn"] = data["gatewayArn"]
    return out
