"""Generated from Smithy shape ``com.amazonaws.deadline#ExceptionContext``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.string

ExceptionContext: TypeAlias = dict[
    "capo_deadline.types.string.String", "capo_deadline.types.string.String"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExceptionContext:
    out: ExceptionContext = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
