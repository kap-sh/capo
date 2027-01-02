"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#UpdatePhoneNumberRequestItemList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.update_phone_number_request_item

UpdatePhoneNumberRequestItemList: TypeAlias = list[
    "capo_chime_sdk_voice.types.update_phone_number_request_item.UpdatePhoneNumberRequestItem"
]


# --- restJson1 ser/de ---
def _serialize_json(value: UpdatePhoneNumberRequestItemList) -> list:
    import capo_chime_sdk_voice.types.update_phone_number_request_item

    out: list = []
    for item in value:
        out.append(
            capo_chime_sdk_voice.types.update_phone_number_request_item._serialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: UpdatePhoneNumberRequestItemList) -> list[Any]:
    import capo_chime_sdk_voice.types.update_phone_number_request_item

    return [
        capo_chime_sdk_voice.types.update_phone_number_request_item._redact_sensitive(
            item
        )
        for item in value
    ]
