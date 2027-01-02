"""Generated from Smithy shape ``com.amazonaws.chime#PhoneNumberErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_chime.types.phone_number_error

PhoneNumberErrorList: TypeAlias = list[
    "capo_chime.types.phone_number_error.PhoneNumberError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PhoneNumberErrorList:
    import capo_chime.types.phone_number_error

    out: PhoneNumberErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_chime.types.phone_number_error._deserialize_json(item))
    return out
