"""Generated from Smithy shape ``com.amazonaws.connect#SearchContactsAdditionalTimeRange``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.search_contacts_additional_time_range_criteria_list
    import capo_connect.types.search_contacts_match_type


class SearchContactsAdditionalTimeRange(TypedDict, closed=True):
    criteria: "capo_connect.types.search_contacts_additional_time_range_criteria_list.SearchContactsAdditionalTimeRangeCriteriaList"
    """<p>List of criteria of the time range to additionally filter on.</p>"""
    match_type: "capo_connect.types.search_contacts_match_type.SearchContactsMatchType"
    """<p>The match type combining multiple time range filters.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SearchContactsAdditionalTimeRange) -> dict:
    out: dict = {}
    import capo_connect.types.search_contacts_additional_time_range_criteria_list

    out["Criteria"] = (
        capo_connect.types.search_contacts_additional_time_range_criteria_list._serialize_json(
            value["criteria"]
        )
    )
    import capo_connect.types.search_contacts_match_type

    out["MatchType"] = capo_connect.types.search_contacts_match_type._serialize_json(
        value["match_type"]
    )
    return out
