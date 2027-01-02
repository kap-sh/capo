"""Generated from Smithy shape ``com.amazonaws.mediatailor#__listOfSourceLocation``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediatailor.types.source_location

__listOfSourceLocation: TypeAlias = list[
    "capo_mediatailor.types.source_location.SourceLocation"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfSourceLocation:
    import capo_mediatailor.types.source_location

    out: __listOfSourceLocation = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediatailor.types.source_location._deserialize_json(item))
    return out
