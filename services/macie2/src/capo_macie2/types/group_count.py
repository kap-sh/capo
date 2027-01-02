"""Generated from Smithy shape ``com.amazonaws.macie2#GroupCount``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__long
    import capo_macie2.types.__string


class GroupCount(TypedDict, closed=True):
    count: NotRequired["capo_macie2.types.__long.__long"]
    """<p>The total number of findings in the group of query results.</p>"""
    group_key: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The name of the property that defines the group in the query results, as specified by the groupBy property in the query request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GroupCount:
    out: GroupCount = {}  # type: ignore[typeddict-item]
    if data.get("count") is not None:
        out["count"] = data["count"]
    if data.get("groupKey") is not None:
        out["group_key"] = data["groupKey"]
    return out
