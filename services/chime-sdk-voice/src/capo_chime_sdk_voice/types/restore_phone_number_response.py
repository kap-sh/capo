"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#RestorePhoneNumberResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.phone_number


class RestorePhoneNumberResponse(TypedDict, closed=True):
    phone_number: NotRequired["capo_chime_sdk_voice.types.phone_number.PhoneNumber"]
    """<p>The restored phone number.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RestorePhoneNumberResponse:
    out: RestorePhoneNumberResponse = {}  # type: ignore[typeddict-item]
    if data.get("PhoneNumber") is not None:
        import capo_chime_sdk_voice.types.phone_number

        out["phone_number"] = capo_chime_sdk_voice.types.phone_number._deserialize_json(
            data["PhoneNumber"]
        )
    return out


def _redact_sensitive(value: RestorePhoneNumberResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "phone_number" in value:
        import capo_chime_sdk_voice.types.phone_number

        out["phone_number"] = capo_chime_sdk_voice.types.phone_number._redact_sensitive(
            value["phone_number"]
        )
    return out
