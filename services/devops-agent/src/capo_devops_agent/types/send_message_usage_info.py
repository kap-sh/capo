"""Generated from Smithy shape ``com.amazonaws.devopsagent#SendMessageUsageInfo``."""

from typing_extensions import NotRequired, TypedDict


class SendMessageUsageInfo(TypedDict, closed=True):
    input_tokens: NotRequired["int"]
    """<p>Number of input tokens</p>"""
    output_tokens: NotRequired["int"]
    """<p>Number of output tokens</p>"""
    total_tokens: NotRequired["int"]
    """<p>Total tokens used</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SendMessageUsageInfo:
    out: SendMessageUsageInfo = {}  # type: ignore[typeddict-item]
    if data.get("inputTokens") is not None:
        out["input_tokens"] = data["inputTokens"]
    if data.get("outputTokens") is not None:
        out["output_tokens"] = data["outputTokens"]
    if data.get("totalTokens") is not None:
        out["total_tokens"] = data["totalTokens"]
    return out
