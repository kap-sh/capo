"""Generated from Smithy shape ``com.amazonaws.codeguruprofiler#UnprocessedEndTimeMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeguruprofiler.types.list_of_timestamps

UnprocessedEndTimeMap: TypeAlias = dict[
    "str", "capo_codeguruprofiler.types.list_of_timestamps.ListOfTimestamps"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UnprocessedEndTimeMap:
    out: UnprocessedEndTimeMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_codeguruprofiler.types.list_of_timestamps

        out[key] = capo_codeguruprofiler.types.list_of_timestamps._deserialize_json(
            value
        )
    return out
