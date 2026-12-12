"""Generated from Smithy shape ``com.amazonaws.partnercentralanalytics#InitialDeliveryProgress``."""

from typing_extensions import NotRequired, TypedDict


class InitialDeliveryProgress(TypedDict, closed=True):
    days_delivered: NotRequired["int"]
    """The number of days of history delivered to your bucket so far. Zero before the first day is delivered."""
    days_total: NotRequired["int"]
    """The total number of days of history the initial delivery covers, from the dataset's first available date up to the most recent complete day."""


# --- restJson1 ser/de ---
def serialize_json(value: InitialDeliveryProgress) -> dict:
    out: dict = {}
    if "days_delivered" in value:
        out["daysDelivered"] = value["days_delivered"]
    if "days_total" in value:
        out["daysTotal"] = value["days_total"]
    return out


def deserialize_json(data: dict) -> InitialDeliveryProgress:
    out: InitialDeliveryProgress = {}  # type: ignore[typeddict-item]
    if data.get("daysDelivered") is not None:
        out["days_delivered"] = data["daysDelivered"]
    if data.get("daysTotal") is not None:
        out["days_total"] = data["daysTotal"]
    return out
