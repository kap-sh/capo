"""Generated from Smithy shape ``com.amazonaws.chime#GetPhoneNumberOrderRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime.types.guid_string


class GetPhoneNumberOrderRequest(TypedDict, closed=True):
    phone_number_order_id: "capo_chime.types.guid_string.GuidString"
    """<p>The ID for the phone number order.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetPhoneNumberOrderRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetPhoneNumberOrderRequest:
    out: GetPhoneNumberOrderRequest = {}  # type: ignore[typeddict-item]
    if data.get("PhoneNumberOrderId") is not None:
        out["phone_number_order_id"] = data["PhoneNumberOrderId"]
    else:
        out["phone_number_order_id"] = ""
    return out
