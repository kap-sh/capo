"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#PhoneNumberCountriesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.phone_number_country

PhoneNumberCountriesList: TypeAlias = list[
    "capo_chime_sdk_voice.types.phone_number_country.PhoneNumberCountry"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PhoneNumberCountriesList:
    import capo_chime_sdk_voice.types.phone_number_country

    out: PhoneNumberCountriesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_chime_sdk_voice.types.phone_number_country._deserialize_json(item)
        )
    return out
