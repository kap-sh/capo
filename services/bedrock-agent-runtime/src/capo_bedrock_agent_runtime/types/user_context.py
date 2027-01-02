"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#UserContext``."""

from typing_extensions import TypedDict


class UserContext(TypedDict, closed=True):
    user_id: "str"
    """<p>The identifier of the user making the retrieval request.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UserContext) -> dict:
    out: dict = {}
    out["userId"] = value["user_id"]
    return out
