"""Generated from Smithy shape ``com.amazonaws.appmonetization#SubscriptionGroup``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.count
    import capo_appmonetization.types.group_key


class SubscriptionGroup(TypedDict, closed=True):
    key: "capo_appmonetization.types.group_key.GroupKey"
    """The value of the groupBy dimension for this row."""
    count: "capo_appmonetization.types.count.Count"
    """The number of subscribers in this group."""


# --- restJson1 ser/de ---
def serialize_json(value: SubscriptionGroup) -> dict:
    out: dict = {}
    out["key"] = value["key"]
    out["count"] = value["count"]
    return out


def deserialize_json(data: dict) -> SubscriptionGroup:
    out: SubscriptionGroup = {}  # type: ignore[typeddict-item]
    if data.get("key") is not None:
        out["key"] = data["key"]
    else:
        out["key"] = ""
    if data.get("count") is not None:
        out["count"] = data["count"]
    else:
        out["count"] = 0
    return out
