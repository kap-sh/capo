"""Generated from Smithy shape ``com.amazonaws.assurance#DiscoveredResourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.discovered_resource

DiscoveredResourceList: TypeAlias = list[
    "capo_assurance.types.discovered_resource.DiscoveredResource"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> DiscoveredResourceList:
    import capo_assurance.types.discovered_resource

    out: DiscoveredResourceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_assurance.types.discovered_resource._deserialize_cbor(item))
    return out
