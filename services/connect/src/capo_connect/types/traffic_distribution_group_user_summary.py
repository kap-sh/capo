"""Generated from Smithy shape ``com.amazonaws.connect#TrafficDistributionGroupUserSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.user_id


class TrafficDistributionGroupUserSummary(TypedDict, closed=True):
    user_id: NotRequired["capo_connect.types.user_id.UserId"]
    """<p>The identifier for the user. This can be the ID or the ARN of the user.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TrafficDistributionGroupUserSummary:
    out: TrafficDistributionGroupUserSummary = {}  # type: ignore[typeddict-item]
    if data.get("UserId") is not None:
        out["user_id"] = data["UserId"]
    return out
