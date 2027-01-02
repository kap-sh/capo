"""Generated from Smithy shape ``com.amazonaws.devopsguru#ServiceResourceCosts``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_guru.types.service_resource_cost

ServiceResourceCosts: TypeAlias = list[
    "capo_devops_guru.types.service_resource_cost.ServiceResourceCost"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ServiceResourceCosts:
    import capo_devops_guru.types.service_resource_cost

    out: ServiceResourceCosts = []
    for item in data:
        if item is None:
            continue
        out.append(capo_devops_guru.types.service_resource_cost._deserialize_json(item))
    return out
