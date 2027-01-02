"""Generated from Smithy shape ``com.amazonaws.batch#ComputeEnvironmentOrders``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.compute_environment_order

ComputeEnvironmentOrders: TypeAlias = list[
    "capo_batch.types.compute_environment_order.ComputeEnvironmentOrder"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ComputeEnvironmentOrders) -> list:
    import capo_batch.types.compute_environment_order

    out: list = []
    for item in value:
        out.append(capo_batch.types.compute_environment_order._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ComputeEnvironmentOrders:
    import capo_batch.types.compute_environment_order

    out: ComputeEnvironmentOrders = []
    for item in data:
        if item is None:
            continue
        out.append(capo_batch.types.compute_environment_order._deserialize_json(item))
    return out
