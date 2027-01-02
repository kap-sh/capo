"""Generated from Smithy shape ``com.amazonaws.mediapackage#__listOfHarvestJob``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediapackage.types.harvest_job

__listOfHarvestJob: TypeAlias = list["capo_mediapackage.types.harvest_job.HarvestJob"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfHarvestJob:
    import capo_mediapackage.types.harvest_job

    out: __listOfHarvestJob = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediapackage.types.harvest_job._deserialize_json(item))
    return out
