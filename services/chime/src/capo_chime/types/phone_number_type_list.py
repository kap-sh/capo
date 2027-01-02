"""Generated from Smithy shape ``com.amazonaws.chime#PhoneNumberTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_chime.types.phone_number_type

PhoneNumberTypeList: TypeAlias = list[
    "capo_chime.types.phone_number_type.PhoneNumberType"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PhoneNumberTypeList:
    import capo_chime.types.phone_number_type

    out: PhoneNumberTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_chime.types.phone_number_type._deserialize_json(item))
    return out
