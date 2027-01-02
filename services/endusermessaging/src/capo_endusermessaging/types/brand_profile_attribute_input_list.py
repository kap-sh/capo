"""Generated from Smithy shape ``com.amazonaws.endusermessaging#BrandProfileAttributeInputList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_endusermessaging.types.brand_profile_attribute_input

BrandProfileAttributeInputList: TypeAlias = list[
    "capo_endusermessaging.types.brand_profile_attribute_input.BrandProfileAttributeInput"
]


# --- restJson1 ser/de ---
def _serialize_json(value: BrandProfileAttributeInputList) -> list:
    import capo_endusermessaging.types.brand_profile_attribute_input

    out: list = []
    for item in value:
        out.append(
            capo_endusermessaging.types.brand_profile_attribute_input._serialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: BrandProfileAttributeInputList) -> list[Any]:
    import capo_endusermessaging.types.brand_profile_attribute_input

    return [
        capo_endusermessaging.types.brand_profile_attribute_input._redact_sensitive(
            item
        )
        for item in value
    ]
