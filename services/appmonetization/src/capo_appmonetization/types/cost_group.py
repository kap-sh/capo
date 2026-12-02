"""Generated from Smithy shape ``com.amazonaws.appmonetization#CostGroup``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.cost_value
    import capo_appmonetization.types.group_key


class CostGroup(TypedDict, closed=True):
    key: "capo_appmonetization.types.group_key.GroupKey"
    """The value of the groupBy dimension for this row."""
    cost: "capo_appmonetization.types.cost_value.CostValue"
    """The cost attributed to this group."""


# --- restJson1 ser/de ---
def serialize_json(value: CostGroup) -> dict:
    out: dict = {}
    out["key"] = value["key"]
    out["cost"] = value["cost"]
    return out


def deserialize_json(data: dict) -> CostGroup:
    out: CostGroup = {}  # type: ignore[typeddict-item]
    if data.get("key") is not None:
        out["key"] = data["key"]
    else:
        out["key"] = ""
    if data.get("cost") is not None:
        out["cost"] = data["cost"]
    else:
        out["cost"] = ""
    return out
