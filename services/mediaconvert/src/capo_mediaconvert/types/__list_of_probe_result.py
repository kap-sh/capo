"""Generated from Smithy shape ``com.amazonaws.mediaconvert#__listOfProbeResult``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediaconvert.types.probe_result

__listOfProbeResult: TypeAlias = list[
    "capo_mediaconvert.types.probe_result.ProbeResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfProbeResult:
    import capo_mediaconvert.types.probe_result

    out: __listOfProbeResult = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediaconvert.types.probe_result._deserialize_json(item))
    return out
