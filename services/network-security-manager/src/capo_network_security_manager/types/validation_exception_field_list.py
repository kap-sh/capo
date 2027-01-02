"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#ValidationExceptionFieldList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_network_security_manager.types.validation_exception_field

ValidationExceptionFieldList: TypeAlias = list[
    "capo_network_security_manager.types.validation_exception_field.ValidationExceptionField"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ValidationExceptionFieldList:
    import capo_network_security_manager.types.validation_exception_field

    out: ValidationExceptionFieldList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_network_security_manager.types.validation_exception_field._deserialize_json(
                item
            )
        )
    return out
