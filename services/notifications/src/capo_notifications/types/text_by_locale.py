"""Generated from Smithy shape ``com.amazonaws.notifications#TextByLocale``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_notifications.types.locale_code

TextByLocale: TypeAlias = dict["capo_notifications.types.locale_code.LocaleCode", "str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TextByLocale:
    out: TextByLocale = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
