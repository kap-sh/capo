"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#PhoneNumberAssociationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.phone_number_association

PhoneNumberAssociationList: TypeAlias = list[
    "capo_chime_sdk_voice.types.phone_number_association.PhoneNumberAssociation"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PhoneNumberAssociationList:
    import capo_chime_sdk_voice.types.phone_number_association

    out: PhoneNumberAssociationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_chime_sdk_voice.types.phone_number_association._deserialize_json(item)
        )
    return out
