"""Generated from Smithy shape ``com.amazonaws.guardduty#AutonomousSystem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.integer
    import capo_guardduty.types.string


class AutonomousSystem(TypedDict, closed=True):
    name: NotRequired["capo_guardduty.types.string.String"]
    """<p>Name associated with the Autonomous System (AS).</p>"""
    number: NotRequired["capo_guardduty.types.integer.Integer"]
    """<p>The unique number that identifies the Autonomous System (AS).</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AutonomousSystem:
    out: AutonomousSystem = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("number") is not None:
        out["number"] = data["number"]
    return out
