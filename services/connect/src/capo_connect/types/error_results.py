"""Generated from Smithy shape ``com.amazonaws.connect#ErrorResults``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.error_result

ErrorResults: TypeAlias = list["capo_connect.types.error_result.ErrorResult"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ErrorResults:
    import capo_connect.types.error_result

    out: ErrorResults = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.error_result._deserialize_json(item))
    return out
