"""Generated from Smithy shape ``com.amazonaws.billingconductor#DisassociateResourcesResponseList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_billingconductor.types.disassociate_resource_response_element

DisassociateResourcesResponseList: TypeAlias = list[
    "capo_billingconductor.types.disassociate_resource_response_element.DisassociateResourceResponseElement"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DisassociateResourcesResponseList:
    import capo_billingconductor.types.disassociate_resource_response_element

    out: DisassociateResourcesResponseList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_billingconductor.types.disassociate_resource_response_element._deserialize_json(
                item
            )
        )
    return out
