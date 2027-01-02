"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfMultiplexSummary``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.multiplex_summary

__listOfMultiplexSummary: TypeAlias = list[
    "capo_medialive.types.multiplex_summary.MultiplexSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfMultiplexSummary:
    import capo_medialive.types.multiplex_summary

    out: __listOfMultiplexSummary = []
    for item in data:
        if item is None:
            continue
        out.append(capo_medialive.types.multiplex_summary._deserialize_json(item))
    return out
