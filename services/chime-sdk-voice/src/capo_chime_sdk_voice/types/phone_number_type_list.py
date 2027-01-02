"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#PhoneNumberTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.phone_number_type

PhoneNumberTypeList: TypeAlias = list[
    "capo_chime_sdk_voice.types.phone_number_type.PhoneNumberType"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PhoneNumberTypeList:
    import capo_chime_sdk_voice.types.phone_number_type

    out: PhoneNumberTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_chime_sdk_voice.types.phone_number_type._deserialize_json(item))
    return out
