"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#HarnessReasoningTextBlock``."""

from typing_extensions import NotRequired, TypedDict


class HarnessReasoningTextBlock(TypedDict, closed=True):
    text: "str"
    """<p>The reasoning text.</p>"""
    signature: NotRequired["str"]
    """<p>Signature for verifying the reasoning content.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: HarnessReasoningTextBlock) -> dict:
    out: dict = {}
    out["text"] = value["text"]
    if "signature" in value:
        out["signature"] = value["signature"]
    return out
