"""Generated from Smithy shape ``com.amazonaws.medialive#__listOfSignalMapSummary``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_medialive.types.signal_map_summary

__listOfSignalMapSummary: TypeAlias = list[
    "capo_medialive.types.signal_map_summary.SignalMapSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfSignalMapSummary:
    import capo_medialive.types.signal_map_summary

    out: __listOfSignalMapSummary = []
    for item in data:
        if item is None:
            continue
        out.append(capo_medialive.types.signal_map_summary._deserialize_json(item))
    return out
