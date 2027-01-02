"""Generated from Smithy shape ``com.amazonaws.context#ResourceSelectorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.resource_selector

ResourceSelectorList: TypeAlias = list[
    "capo_context.types.resource_selector.ResourceSelector"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ResourceSelectorList) -> list:
    import capo_context.types.resource_selector

    out: list = []
    for item in value:
        out.append(capo_context.types.resource_selector._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> ResourceSelectorList:
    import capo_context.types.resource_selector

    out: ResourceSelectorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_context.types.resource_selector._deserialize_cbor(item))
    return out
