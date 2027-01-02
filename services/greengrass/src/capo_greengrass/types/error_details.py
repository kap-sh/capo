"""Generated from Smithy shape ``com.amazonaws.greengrass#ErrorDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_greengrass.types.error_detail

ErrorDetails: TypeAlias = list["capo_greengrass.types.error_detail.ErrorDetail"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ErrorDetails:
    import capo_greengrass.types.error_detail

    out: ErrorDetails = []
    for item in data:
        if item is None:
            continue
        out.append(capo_greengrass.types.error_detail._deserialize_json(item))
    return out
