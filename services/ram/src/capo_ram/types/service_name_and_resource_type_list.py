"""Generated from Smithy shape ``com.amazonaws.ram#ServiceNameAndResourceTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ram.types.service_name_and_resource_type

ServiceNameAndResourceTypeList: TypeAlias = list[
    "capo_ram.types.service_name_and_resource_type.ServiceNameAndResourceType"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ServiceNameAndResourceTypeList:
    import capo_ram.types.service_name_and_resource_type

    out: ServiceNameAndResourceTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ram.types.service_name_and_resource_type._deserialize_json(item)
        )
    return out
