"""Generated from Smithy shape ``com.amazonaws.inspector2#Counts``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.agg_counts
    import capo_inspector2.types.group_key


class Counts(TypedDict, closed=True):
    count: "capo_inspector2.types.agg_counts.AggCounts"
    """<p>The number of resources.</p>"""
    group_key: NotRequired["capo_inspector2.types.group_key.GroupKey"]
    """<p>The key associated with this group</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Counts:
    out: Counts = {}  # type: ignore[typeddict-item]
    if data.get("count") is not None:
        out["count"] = data["count"]
    else:
        out["count"] = 0
    if data.get("groupKey") is not None:
        out["group_key"] = data["groupKey"]
    return out
