"""Generated from Smithy shape ``com.amazonaws.batch#ServiceEnvironmentOrders``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.service_environment_order

ServiceEnvironmentOrders: TypeAlias = list[
    "capo_batch.types.service_environment_order.ServiceEnvironmentOrder"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ServiceEnvironmentOrders) -> list:
    import capo_batch.types.service_environment_order

    out: list = []
    for item in value:
        out.append(capo_batch.types.service_environment_order._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ServiceEnvironmentOrders:
    import capo_batch.types.service_environment_order

    out: ServiceEnvironmentOrders = []
    for item in data:
        if item is None:
            continue
        out.append(capo_batch.types.service_environment_order._deserialize_json(item))
    return out
