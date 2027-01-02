"""Generated from Smithy shape ``com.amazonaws.guardduty#Total``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.string


class Total(TypedDict, closed=True):
    amount: NotRequired["capo_guardduty.types.string.String"]
    """<p>The total usage.</p>"""
    unit: NotRequired["capo_guardduty.types.string.String"]
    """<p>The currency unit that the amount is given in.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Total:
    out: Total = {}  # type: ignore[typeddict-item]
    if data.get("amount") is not None:
        out["amount"] = data["amount"]
    if data.get("unit") is not None:
        out["unit"] = data["unit"]
    return out
