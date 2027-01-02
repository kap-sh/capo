"""Generated from Smithy shape ``com.amazonaws.mediapackagev2#HarvestJobsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediapackagev2.types.harvest_job

HarvestJobsList: TypeAlias = list["capo_mediapackagev2.types.harvest_job.HarvestJob"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> HarvestJobsList:
    import capo_mediapackagev2.types.harvest_job

    out: HarvestJobsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediapackagev2.types.harvest_job._deserialize_json(item))
    return out
