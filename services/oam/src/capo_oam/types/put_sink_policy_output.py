"""Generated from Smithy shape ``com.amazonaws.oam#PutSinkPolicyOutput``."""

from typing_extensions import NotRequired, TypedDict


class PutSinkPolicyOutput(TypedDict, closed=True):
    sink_arn: NotRequired["str"]
    """<p>The ARN of the sink.</p>"""
    sink_id: NotRequired["str"]
    """<p>The random ID string that Amazon Web Services generated as part of the sink ARN.</p>"""
    policy: NotRequired["str"]
    """<p>The policy that you specified.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PutSinkPolicyOutput:
    out: PutSinkPolicyOutput = {}  # type: ignore[typeddict-item]
    if data.get("SinkArn") is not None:
        out["sink_arn"] = data["SinkArn"]
    if data.get("SinkId") is not None:
        out["sink_id"] = data["SinkId"]
    if data.get("Policy") is not None:
        out["policy"] = data["Policy"]
    return out
