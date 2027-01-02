"""Generated from Smithy shape ``com.amazonaws.appsync#CodeErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appsync.types.code_error

CodeErrors: TypeAlias = list["capo_appsync.types.code_error.CodeError"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CodeErrors:
    import capo_appsync.types.code_error

    out: CodeErrors = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appsync.types.code_error._deserialize_json(item))
    return out
