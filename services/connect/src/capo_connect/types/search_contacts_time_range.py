"""Generated from Smithy shape ``com.amazonaws.connect#SearchContactsTimeRange``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.search_contacts_time_range_type
    import capo_connect.types.timestamp


class SearchContactsTimeRange(TypedDict, closed=True):
    type: (
        "capo_connect.types.search_contacts_time_range_type.SearchContactsTimeRangeType"
    )
    """<p>The type of timestamp to search.</p>"""
    start_time: "capo_connect.types.timestamp.Timestamp"
    """<p>The start time of the time range.</p>"""
    end_time: "capo_connect.types.timestamp.Timestamp"
    """<p>The end time of the time range.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SearchContactsTimeRange) -> dict:
    out: dict = {}
    import capo_connect.types.search_contacts_time_range_type

    out["Type"] = capo_connect.types.search_contacts_time_range_type._serialize_json(
        value["type"]
    )
    import capo_connect.types.timestamp

    out["StartTime"] = capo_connect.types.timestamp._serialize_json(value["start_time"])
    import capo_connect.types.timestamp

    out["EndTime"] = capo_connect.types.timestamp._serialize_json(value["end_time"])
    return out
