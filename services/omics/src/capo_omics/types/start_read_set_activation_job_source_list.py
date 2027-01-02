"""Generated from Smithy shape ``com.amazonaws.omics#StartReadSetActivationJobSourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_omics.types.start_read_set_activation_job_source_item

StartReadSetActivationJobSourceList: TypeAlias = list[
    "capo_omics.types.start_read_set_activation_job_source_item.StartReadSetActivationJobSourceItem"
]


# --- restJson1 ser/de ---
def _serialize_json(value: StartReadSetActivationJobSourceList) -> list:
    import capo_omics.types.start_read_set_activation_job_source_item

    out: list = []
    for item in value:
        out.append(
            capo_omics.types.start_read_set_activation_job_source_item._serialize_json(
                item
            )
        )
    return out
