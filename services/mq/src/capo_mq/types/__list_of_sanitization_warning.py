"""Generated from Smithy shape ``com.amazonaws.mq#__listOfSanitizationWarning``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mq.types.sanitization_warning

__listOfSanitizationWarning: TypeAlias = list[
    "capo_mq.types.sanitization_warning.SanitizationWarning"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfSanitizationWarning:
    import capo_mq.types.sanitization_warning

    out: __listOfSanitizationWarning = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mq.types.sanitization_warning._deserialize_json(item))
    return out
