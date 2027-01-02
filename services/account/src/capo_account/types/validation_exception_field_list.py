"""Generated from Smithy shape ``com.amazonaws.account#ValidationExceptionFieldList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_account.types.validation_exception_field

ValidationExceptionFieldList: TypeAlias = list[
    "capo_account.types.validation_exception_field.ValidationExceptionField"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ValidationExceptionFieldList:
    import capo_account.types.validation_exception_field

    out: ValidationExceptionFieldList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_account.types.validation_exception_field._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: ValidationExceptionFieldList) -> list[Any]:
    import capo_account.types.validation_exception_field

    return [
        capo_account.types.validation_exception_field._redact_sensitive(item)
        for item in value
    ]
