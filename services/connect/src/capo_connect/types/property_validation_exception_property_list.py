"""Generated from Smithy shape ``com.amazonaws.connect#PropertyValidationExceptionPropertyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.property_validation_exception_property

PropertyValidationExceptionPropertyList: TypeAlias = list[
    "capo_connect.types.property_validation_exception_property.PropertyValidationExceptionProperty"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PropertyValidationExceptionPropertyList:
    import capo_connect.types.property_validation_exception_property

    out: PropertyValidationExceptionPropertyList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.property_validation_exception_property._deserialize_json(
                item
            )
        )
    return out
