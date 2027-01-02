"""Generated from Smithy shape ``com.amazonaws.braket#JobEvents``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_braket.types.job_event_details

JobEvents: TypeAlias = list["capo_braket.types.job_event_details.JobEventDetails"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> JobEvents:
    import capo_braket.types.job_event_details

    out: JobEvents = []
    for item in data:
        if item is None:
            continue
        out.append(capo_braket.types.job_event_details._deserialize_json(item))
    return out
