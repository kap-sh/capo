"""Generated from Smithy shape ``com.amazonaws.opensearch#DomainMaintenanceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.domain_maintenance_details

DomainMaintenanceList: TypeAlias = list[
    "capo_opensearch.types.domain_maintenance_details.DomainMaintenanceDetails"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DomainMaintenanceList:
    import capo_opensearch.types.domain_maintenance_details

    out: DomainMaintenanceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_opensearch.types.domain_maintenance_details._deserialize_json(item)
        )
    return out
