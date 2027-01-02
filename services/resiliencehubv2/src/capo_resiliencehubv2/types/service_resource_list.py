"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ServiceResourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.service_resource

ServiceResourceList: TypeAlias = list[
    "capo_resiliencehubv2.types.service_resource.ServiceResource"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ServiceResourceList:
    import capo_resiliencehubv2.types.service_resource

    out: ServiceResourceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_resiliencehubv2.types.service_resource._deserialize_json(item))
    return out
