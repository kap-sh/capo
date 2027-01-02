"""Generated from Smithy shape ``com.amazonaws.deadline#WorkerAmountCapabilityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.worker_amount_capability

WorkerAmountCapabilityList: TypeAlias = list[
    "capo_deadline.types.worker_amount_capability.WorkerAmountCapability"
]


# --- restJson1 ser/de ---
def _serialize_json(value: WorkerAmountCapabilityList) -> list:
    import capo_deadline.types.worker_amount_capability

    out: list = []
    for item in value:
        out.append(capo_deadline.types.worker_amount_capability._serialize_json(item))
    return out
