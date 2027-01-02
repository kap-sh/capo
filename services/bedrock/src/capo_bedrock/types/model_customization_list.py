"""Generated from Smithy shape ``com.amazonaws.bedrock#ModelCustomizationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.model_customization

ModelCustomizationList: TypeAlias = list[
    "capo_bedrock.types.model_customization.ModelCustomization"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ModelCustomizationList:
    import capo_bedrock.types.model_customization

    out: ModelCustomizationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_bedrock.types.model_customization._deserialize_json(item))
    return out
