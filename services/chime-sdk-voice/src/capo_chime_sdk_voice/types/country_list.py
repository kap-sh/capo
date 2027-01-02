"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#CountryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.country

CountryList: TypeAlias = list["capo_chime_sdk_voice.types.country.Country"]


# --- restJson1 ser/de ---
def _serialize_json(value: CountryList) -> list:
    return list(value)
