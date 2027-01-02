"""Generated from Smithy shape ``com.amazonaws.devopsguru#ServiceHealths``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_guru.types.service_health

ServiceHealths: TypeAlias = list["capo_devops_guru.types.service_health.ServiceHealth"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ServiceHealths:
    import capo_devops_guru.types.service_health

    out: ServiceHealths = []
    for item in data:
        if item is None:
            continue
        out.append(capo_devops_guru.types.service_health._deserialize_json(item))
    return out
