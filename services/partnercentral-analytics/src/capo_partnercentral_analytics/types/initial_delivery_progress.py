"""Generated from Smithy shape ``com.amazonaws.partnercentralanalytics#InitialDeliveryProgress``."""

from typing_extensions import NotRequired, TypedDict


class InitialDeliveryProgress(TypedDict, closed=True):
    days_delivered: NotRequired["int"]
    """The number of days of history delivered to your bucket so far. Zero before the first day is delivered."""
    days_total: NotRequired["int"]
    """The total number of days of history the initial delivery covers, from the dataset's first available date up to the most recent complete day."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InitialDeliveryProgress:
    out: InitialDeliveryProgress = {}  # type: ignore[typeddict-item]
    if data.get("daysDelivered") is not None:
        out["days_delivered"] = data["daysDelivered"]
    if data.get("daysTotal") is not None:
        out["days_total"] = data["daysTotal"]
    return out
