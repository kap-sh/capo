"""Generated from Smithy shape ``com.amazonaws.guardduty#ActivityWindow``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.timestamp


class ActivityWindow(TypedDict, closed=True):
    first_seen_at: NotRequired["capo_guardduty.types.timestamp.Timestamp"]
    """<p>The timestamp at which the activity was first observed.</p>"""
    last_seen_at: NotRequired["capo_guardduty.types.timestamp.Timestamp"]
    """<p>The timestamp at which the activity was last observed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ActivityWindow:
    out: ActivityWindow = {}  # type: ignore[typeddict-item]
    if data.get("firstSeenAt") is not None:
        import capo_guardduty.types.timestamp

        out["first_seen_at"] = capo_guardduty.types.timestamp._deserialize_json(
            data["firstSeenAt"]
        )
    if data.get("lastSeenAt") is not None:
        import capo_guardduty.types.timestamp

        out["last_seen_at"] = capo_guardduty.types.timestamp._deserialize_json(
            data["lastSeenAt"]
        )
    return out
