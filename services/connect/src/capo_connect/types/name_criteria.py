"""Generated from Smithy shape ``com.amazonaws.connect#NameCriteria``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.search_contacts_match_type
    import capo_connect.types.search_text_list


class NameCriteria(TypedDict, closed=True):
    search_text: "capo_connect.types.search_text_list.SearchTextList"
    """<p>The words or phrases used to match the contact name.</p>"""
    match_type: "capo_connect.types.search_contacts_match_type.SearchContactsMatchType"
    """<p>The match type combining name search criteria using multiple search texts in a name criteria.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: NameCriteria) -> dict:
    out: dict = {}
    import capo_connect.types.search_text_list

    out["SearchText"] = capo_connect.types.search_text_list._serialize_json(
        value["search_text"]
    )
    import capo_connect.types.search_contacts_match_type

    out["MatchType"] = capo_connect.types.search_contacts_match_type._serialize_json(
        value["match_type"]
    )
    return out


def _redact_sensitive(value: NameCriteria) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "search_text" in value:
        import capo_connect.types.search_text_list

        out["search_text"] = capo_connect.types.search_text_list._redact_sensitive(
            value["search_text"]
        )
    return out
