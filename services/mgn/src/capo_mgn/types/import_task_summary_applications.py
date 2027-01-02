"""Generated from Smithy shape ``com.amazonaws.mgn#ImportTaskSummaryApplications``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.positive_integer


class ImportTaskSummaryApplications(TypedDict, closed=True):
    created_count: "capo_mgn.types.positive_integer.PositiveInteger"
    """<p>Import task summary applications created count.</p>"""
    modified_count: "capo_mgn.types.positive_integer.PositiveInteger"
    """<p>Import task summary applications modified count.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ImportTaskSummaryApplications:
    out: ImportTaskSummaryApplications = {}  # type: ignore[typeddict-item]
    if data.get("createdCount") is not None:
        out["created_count"] = data["createdCount"]
    else:
        out["created_count"] = 0
    if data.get("modifiedCount") is not None:
        out["modified_count"] = data["modifiedCount"]
    else:
        out["modified_count"] = 0
    return out
