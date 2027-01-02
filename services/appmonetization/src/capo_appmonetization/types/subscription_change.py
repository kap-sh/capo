"""Generated from Smithy shape ``com.amazonaws.appmonetization#SubscriptionChange``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.timestamp


class SubscriptionChange(TypedDict, closed=True):
    effective_at: "capo_appmonetization.types.timestamp.Timestamp"
    """The instant the change takes effect: a future period boundary for a scheduled downgrade, or now for a change applied immediately or a no-op."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SubscriptionChange:
    out: SubscriptionChange = {}  # type: ignore[typeddict-item]
    if data.get("effectiveAt") is not None:
        import capo_appmonetization.types.timestamp

        out["effective_at"] = capo_appmonetization.types.timestamp._deserialize_json(
            data["effectiveAt"]
        )
    else:
        import datetime

        out["effective_at"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    return out
