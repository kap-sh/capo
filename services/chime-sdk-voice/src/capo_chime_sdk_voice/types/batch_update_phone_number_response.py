"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#BatchUpdatePhoneNumberResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.phone_number_error_list


class BatchUpdatePhoneNumberResponse(TypedDict, closed=True):
    phone_number_errors: NotRequired[
        "capo_chime_sdk_voice.types.phone_number_error_list.PhoneNumberErrorList"
    ]
    """<p>A list of failed phone numbers and their error messages.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchUpdatePhoneNumberResponse:
    out: BatchUpdatePhoneNumberResponse = {}  # type: ignore[typeddict-item]
    if data.get("PhoneNumberErrors") is not None:
        import capo_chime_sdk_voice.types.phone_number_error_list

        out["phone_number_errors"] = (
            capo_chime_sdk_voice.types.phone_number_error_list._deserialize_json(
                data["PhoneNumberErrors"]
            )
        )
    return out


def _redact_sensitive(value: BatchUpdatePhoneNumberResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "phone_number_errors" in value:
        import capo_chime_sdk_voice.types.phone_number_error_list

        out["phone_number_errors"] = (
            capo_chime_sdk_voice.types.phone_number_error_list._redact_sensitive(
                value["phone_number_errors"]
            )
        )
    return out
