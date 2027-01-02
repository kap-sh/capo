"""Generated from Smithy shape ``com.amazonaws.socialmessaging#MetaWhatsAppUsernameSuggestionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_socialmessaging.types.meta_whats_app_username_value

MetaWhatsAppUsernameSuggestionList: TypeAlias = list[
    "capo_socialmessaging.types.meta_whats_app_username_value.MetaWhatsAppUsernameValue"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MetaWhatsAppUsernameSuggestionList:
    return [item for item in data if item is not None]
