"""Generated from Smithy shape ``com.amazonaws.batch#ComputeEnvironmentDetailList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.compute_environment_detail

ComputeEnvironmentDetailList: TypeAlias = list[
    "capo_batch.types.compute_environment_detail.ComputeEnvironmentDetail"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> ComputeEnvironmentDetailList:
    import capo_batch.types.compute_environment_detail

    out: ComputeEnvironmentDetailList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_batch.types.compute_environment_detail.deserialize_json(item))
    return out
