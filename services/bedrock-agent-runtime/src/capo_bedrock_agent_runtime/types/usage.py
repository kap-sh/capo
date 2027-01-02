"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#Usage``."""

from typing_extensions import NotRequired, TypedDict


class Usage(TypedDict, closed=True):
    input_tokens: NotRequired["int"]
    """<p>Contains information about the input tokens from the foundation model usage.</p>"""
    output_tokens: NotRequired["int"]
    """<p>Contains information about the output tokens from the foundation model usage.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Usage:
    out: Usage = {}  # type: ignore[typeddict-item]
    if data.get("inputTokens") is not None:
        out["input_tokens"] = data["inputTokens"]
    if data.get("outputTokens") is not None:
        out["output_tokens"] = data["outputTokens"]
    return out
