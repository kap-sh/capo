"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#ListSupportedPhoneNumberCountriesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.phone_number_countries_list


class ListSupportedPhoneNumberCountriesResponse(TypedDict, closed=True):
    phone_number_countries: NotRequired[
        "capo_chime_sdk_voice.types.phone_number_countries_list.PhoneNumberCountriesList"
    ]
    """<p>The supported phone number countries.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSupportedPhoneNumberCountriesResponse:
    out: ListSupportedPhoneNumberCountriesResponse = {}  # type: ignore[typeddict-item]
    if data.get("PhoneNumberCountries") is not None:
        import capo_chime_sdk_voice.types.phone_number_countries_list

        out["phone_number_countries"] = (
            capo_chime_sdk_voice.types.phone_number_countries_list._deserialize_json(
                data["PhoneNumberCountries"]
            )
        )
    return out
