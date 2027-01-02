"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfMultiplexProgramSummary``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.multiplex_program_summary

__listOfMultiplexProgramSummary: TypeAlias = list[
    "capo_medialive.types.multiplex_program_summary.MultiplexProgramSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfMultiplexProgramSummary:
    import capo_medialive.types.multiplex_program_summary

    out: __listOfMultiplexProgramSummary = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_medialive.types.multiplex_program_summary._deserialize_json(item)
        )
    return out
