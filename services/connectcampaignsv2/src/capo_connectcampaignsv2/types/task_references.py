"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#TaskReferences``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.reference_name
    import capo_connectcampaignsv2.types.task_reference

TaskReferences: TypeAlias = dict[
    "capo_connectcampaignsv2.types.reference_name.ReferenceName",
    "capo_connectcampaignsv2.types.task_reference.TaskReference",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: TaskReferences) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_connectcampaignsv2.types.task_reference

        out[key] = capo_connectcampaignsv2.types.task_reference._serialize_json(value)
    return out
