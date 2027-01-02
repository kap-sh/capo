"""Generated from Smithy shape ``com.amazonaws.chime#PhoneNumberCountriesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_chime.types.phone_number_country

PhoneNumberCountriesList: TypeAlias = list[
    "capo_chime.types.phone_number_country.PhoneNumberCountry"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PhoneNumberCountriesList:
    import capo_chime.types.phone_number_country

    out: PhoneNumberCountriesList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_chime.types.phone_number_country._deserialize_json(item))
    return out
