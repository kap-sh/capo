"""Generated from Smithy shape ``com.amazonaws.continuum#ValidationProofSettingItems``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_continuum.types.validation_proof_setting_item

ValidationProofSettingItems: TypeAlias = list[
    "capo_continuum.types.validation_proof_setting_item.ValidationProofSettingItem"
]


# --- restJson1 ser/de ---
def serialize_json(value: ValidationProofSettingItems) -> list:
    return list(value)


def deserialize_json(data: list) -> ValidationProofSettingItems:
    return [item for item in data if item is not None]
