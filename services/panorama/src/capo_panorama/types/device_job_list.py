"""Generated from Smithy shape ``com.amazonaws.panorama#DeviceJobList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_panorama.types.device_job

DeviceJobList: TypeAlias = list["capo_panorama.types.device_job.DeviceJob"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DeviceJobList:
    import capo_panorama.types.device_job

    out: DeviceJobList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_panorama.types.device_job._deserialize_json(item))
    return out
