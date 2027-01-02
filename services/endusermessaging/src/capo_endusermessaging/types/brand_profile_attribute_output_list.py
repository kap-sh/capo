"""Generated from Smithy shape ``com.amazonaws.endusermessaging#BrandProfileAttributeOutputList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_endusermessaging.types.brand_profile_attribute_output

BrandProfileAttributeOutputList: TypeAlias = list[
    "capo_endusermessaging.types.brand_profile_attribute_output.BrandProfileAttributeOutput"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BrandProfileAttributeOutputList:
    import capo_endusermessaging.types.brand_profile_attribute_output

    out: BrandProfileAttributeOutputList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_endusermessaging.types.brand_profile_attribute_output._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: BrandProfileAttributeOutputList) -> list[Any]:
    import capo_endusermessaging.types.brand_profile_attribute_output

    return [
        capo_endusermessaging.types.brand_profile_attribute_output._redact_sensitive(
            item
        )
        for item in value
    ]
