"""Generated from Smithy shape ``com.amazonaws.osis#ValidationMessageList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_osis.types.validation_message

ValidationMessageList: TypeAlias = list[
    "capo_osis.types.validation_message.ValidationMessage"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ValidationMessageList:
    import capo_osis.types.validation_message

    out: ValidationMessageList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_osis.types.validation_message._deserialize_json(item))
    return out
