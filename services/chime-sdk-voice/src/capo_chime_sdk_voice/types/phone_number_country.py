"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#PhoneNumberCountry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.alpha2_country_code
    import capo_chime_sdk_voice.types.phone_number_type_list


class PhoneNumberCountry(TypedDict, closed=True):
    country_code: NotRequired[
        "capo_chime_sdk_voice.types.alpha2_country_code.Alpha2CountryCode"
    ]
    """<p>The phone number country code. Format: ISO 3166-1 alpha-2.</p>"""
    supported_phone_number_types: NotRequired[
        "capo_chime_sdk_voice.types.phone_number_type_list.PhoneNumberTypeList"
    ]
    """<p>The supported phone number types.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PhoneNumberCountry:
    out: PhoneNumberCountry = {}  # type: ignore[typeddict-item]
    if data.get("CountryCode") is not None:
        out["country_code"] = data["CountryCode"]
    if data.get("SupportedPhoneNumberTypes") is not None:
        import capo_chime_sdk_voice.types.phone_number_type_list

        out["supported_phone_number_types"] = (
            capo_chime_sdk_voice.types.phone_number_type_list._deserialize_json(
                data["SupportedPhoneNumberTypes"]
            )
        )
    return out
