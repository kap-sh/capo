"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#PhoneNumberOrderList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.phone_number_order

PhoneNumberOrderList: TypeAlias = list[
    "capo_chime_sdk_voice.types.phone_number_order.PhoneNumberOrder"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PhoneNumberOrderList:
    import capo_chime_sdk_voice.types.phone_number_order

    out: PhoneNumberOrderList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_chime_sdk_voice.types.phone_number_order._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: PhoneNumberOrderList) -> list[Any]:
    import capo_chime_sdk_voice.types.phone_number_order

    return [
        capo_chime_sdk_voice.types.phone_number_order._redact_sensitive(item)
        for item in value
    ]
