"""Generated from Smithy shape ``com.amazonaws.codeguruprofiler#ProfilingGroupDescriptions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeguruprofiler.types.profiling_group_description

ProfilingGroupDescriptions: TypeAlias = list[
    "capo_codeguruprofiler.types.profiling_group_description.ProfilingGroupDescription"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProfilingGroupDescriptions:
    import capo_codeguruprofiler.types.profiling_group_description

    out: ProfilingGroupDescriptions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codeguruprofiler.types.profiling_group_description._deserialize_json(
                item
            )
        )
    return out
