"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#SearchAvailablePhoneNumbersResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.e164_phone_number_list
    import capo_chime_sdk_voice.types.string


class SearchAvailablePhoneNumbersResponse(TypedDict, closed=True):
    e164_phone_numbers: NotRequired[
        "capo_chime_sdk_voice.types.e164_phone_number_list.E164PhoneNumberList"
    ]
    """<p>Confines a search to just the phone numbers in the E.164 format.</p>"""
    next_token: NotRequired["capo_chime_sdk_voice.types.string.String"]
    """<p>The token used to return the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SearchAvailablePhoneNumbersResponse:
    out: SearchAvailablePhoneNumbersResponse = {}  # type: ignore[typeddict-item]
    if data.get("E164PhoneNumbers") is not None:
        import capo_chime_sdk_voice.types.e164_phone_number_list

        out["e164_phone_numbers"] = (
            capo_chime_sdk_voice.types.e164_phone_number_list._deserialize_json(
                data["E164PhoneNumbers"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


def _redact_sensitive(value: SearchAvailablePhoneNumbersResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "e164_phone_numbers" in value:
        import capo_chime_sdk_voice.types.e164_phone_number_list

        out["e164_phone_numbers"] = (
            capo_chime_sdk_voice.types.e164_phone_number_list._redact_sensitive(
                value["e164_phone_numbers"]
            )
        )
    return out
