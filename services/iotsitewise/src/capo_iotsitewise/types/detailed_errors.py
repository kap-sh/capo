"""Generated from Smithy shape ``com.amazonaws.iotsitewise#DetailedErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.detailed_error

DetailedErrors: TypeAlias = list["capo_iotsitewise.types.detailed_error.DetailedError"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DetailedErrors:
    import capo_iotsitewise.types.detailed_error

    out: DetailedErrors = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iotsitewise.types.detailed_error._deserialize_json(item))
    return out
