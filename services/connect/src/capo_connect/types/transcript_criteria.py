"""Generated from Smithy shape ``com.amazonaws.connect#TranscriptCriteria``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.participant_role
    import capo_connect.types.search_contacts_match_type
    import capo_connect.types.search_text_list


class TranscriptCriteria(TypedDict, closed=True):
    participant_role: "capo_connect.types.participant_role.ParticipantRole"
    """<p>The participant role in a transcript</p>"""
    search_text: "capo_connect.types.search_text_list.SearchTextList"
    """<p>The words or phrases used to search within a transcript.</p>"""
    match_type: "capo_connect.types.search_contacts_match_type.SearchContactsMatchType"
    """<p>The match type combining search criteria using multiple search texts in a transcript criteria.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TranscriptCriteria) -> dict:
    out: dict = {}
    import capo_connect.types.participant_role

    out["ParticipantRole"] = capo_connect.types.participant_role._serialize_json(
        value["participant_role"]
    )
    import capo_connect.types.search_text_list

    out["SearchText"] = capo_connect.types.search_text_list._serialize_json(
        value["search_text"]
    )
    import capo_connect.types.search_contacts_match_type

    out["MatchType"] = capo_connect.types.search_contacts_match_type._serialize_json(
        value["match_type"]
    )
    return out


def _redact_sensitive(value: TranscriptCriteria) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "search_text" in value:
        import capo_connect.types.search_text_list

        out["search_text"] = capo_connect.types.search_text_list._redact_sensitive(
            value["search_text"]
        )
    return out
