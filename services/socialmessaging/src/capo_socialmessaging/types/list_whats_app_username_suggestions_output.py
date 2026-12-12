"""Generated from Smithy shape ``com.amazonaws.socialmessaging#ListWhatsAppUsernameSuggestionsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_socialmessaging.types.meta_whats_app_username_suggestion_list


class ListWhatsAppUsernameSuggestionsOutput(TypedDict, closed=True):
    meta_username_suggestions: "capo_socialmessaging.types.meta_whats_app_username_suggestion_list.MetaWhatsAppUsernameSuggestionList"
    """<p>The usernames that Meta reserved for the business portfolio. The list is empty when there are none.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListWhatsAppUsernameSuggestionsOutput) -> dict:
    out: dict = {}
    import capo_socialmessaging.types.meta_whats_app_username_suggestion_list

    out["metaUsernameSuggestions"] = (
        capo_socialmessaging.types.meta_whats_app_username_suggestion_list.serialize_json(
            value["meta_username_suggestions"]
        )
    )
    return out


def deserialize_json(data: dict) -> ListWhatsAppUsernameSuggestionsOutput:
    out: ListWhatsAppUsernameSuggestionsOutput = {}  # type: ignore[typeddict-item]
    if data.get("metaUsernameSuggestions") is not None:
        import capo_socialmessaging.types.meta_whats_app_username_suggestion_list

        out["meta_username_suggestions"] = (
            capo_socialmessaging.types.meta_whats_app_username_suggestion_list.deserialize_json(
                data["metaUsernameSuggestions"]
            )
        )
    else:
        out["meta_username_suggestions"] = []
    return out
