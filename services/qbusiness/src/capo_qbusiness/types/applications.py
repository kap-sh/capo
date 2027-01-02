"""Generated from Smithy shape ``com.amazonaws.qbusiness#Applications``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qbusiness.types.application

Applications: TypeAlias = list["capo_qbusiness.types.application.Application"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Applications:
    import capo_qbusiness.types.application

    out: Applications = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qbusiness.types.application._deserialize_json(item))
    return out
