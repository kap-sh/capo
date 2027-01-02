"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#TokenBasedTriggerInput``."""

from typing_extensions import TypedDict


class TokenBasedTriggerInput(TypedDict, closed=True):
    token_count: "int"
    """<p>Number of tokens that trigger memory processing.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TokenBasedTriggerInput) -> dict:
    out: dict = {}
    out["tokenCount"] = value.get("token_count", 5000)
    return out
