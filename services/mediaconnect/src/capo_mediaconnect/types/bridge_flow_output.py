"""Generated from Smithy shape ``com.amazonaws.mediaconnect#BridgeFlowOutput``."""

from typing_extensions import NotRequired, TypedDict


class BridgeFlowOutput(TypedDict, closed=True):
    flow_arn: NotRequired["str"]
    """<p> The Amazon Resource Number (ARN) of the cloud flow.</p>"""
    flow_source_arn: NotRequired["str"]
    """<p> The Amazon Resource Number (ARN) of the flow source.</p>"""
    name: NotRequired["str"]
    """<p> The name of the bridge's output.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BridgeFlowOutput:
    out: BridgeFlowOutput = {}  # type: ignore[typeddict-item]
    if data.get("flowArn") is not None:
        out["flow_arn"] = data["flowArn"]
    if data.get("flowSourceArn") is not None:
        out["flow_source_arn"] = data["flowSourceArn"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    return out
