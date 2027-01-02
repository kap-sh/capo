"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#CreatePhoneNumberOrderResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.phone_number_order


class CreatePhoneNumberOrderResponse(TypedDict, closed=True):
    phone_number_order: NotRequired[
        "capo_chime_sdk_voice.types.phone_number_order.PhoneNumberOrder"
    ]
    """<p>The phone number order details.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreatePhoneNumberOrderResponse:
    out: CreatePhoneNumberOrderResponse = {}  # type: ignore[typeddict-item]
    if data.get("PhoneNumberOrder") is not None:
        import capo_chime_sdk_voice.types.phone_number_order

        out["phone_number_order"] = (
            capo_chime_sdk_voice.types.phone_number_order._deserialize_json(
                data["PhoneNumberOrder"]
            )
        )
    return out


def _redact_sensitive(value: CreatePhoneNumberOrderResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "phone_number_order" in value:
        import capo_chime_sdk_voice.types.phone_number_order

        out["phone_number_order"] = (
            capo_chime_sdk_voice.types.phone_number_order._redact_sensitive(
                value["phone_number_order"]
            )
        )
    return out
