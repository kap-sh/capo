"""Generated from Smithy shape ``com.amazonaws.connect#SearchContactsTimestampCondition``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.search_contacts_time_range_condition_type
    import capo_connect.types.search_contacts_time_range_type


class SearchContactsTimestampCondition(TypedDict, closed=True):
    type: (
        "capo_connect.types.search_contacts_time_range_type.SearchContactsTimeRangeType"
    )
    """<p>Type of the timestamps to use for the filter.</p>"""
    condition_type: "capo_connect.types.search_contacts_time_range_condition_type.SearchContactsTimeRangeConditionType"
    """<p>Condition of the timestamp on the contact.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SearchContactsTimestampCondition) -> dict:
    out: dict = {}
    import capo_connect.types.search_contacts_time_range_type

    out["Type"] = capo_connect.types.search_contacts_time_range_type._serialize_json(
        value["type"]
    )
    import capo_connect.types.search_contacts_time_range_condition_type

    out["ConditionType"] = (
        capo_connect.types.search_contacts_time_range_condition_type._serialize_json(
            value["condition_type"]
        )
    )
    return out
