"""Generated from Smithy shape ``com.amazonaws.omics#ActivateReadSetJobList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_omics.types.activate_read_set_job_item

ActivateReadSetJobList: TypeAlias = list[
    "capo_omics.types.activate_read_set_job_item.ActivateReadSetJobItem"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> ActivateReadSetJobList:
    import capo_omics.types.activate_read_set_job_item

    out: ActivateReadSetJobList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_omics.types.activate_read_set_job_item.deserialize_json(item))
    return out
