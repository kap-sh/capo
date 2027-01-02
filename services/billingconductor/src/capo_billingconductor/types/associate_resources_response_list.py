"""Generated from Smithy shape ``com.amazonaws.billingconductor#AssociateResourcesResponseList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_billingconductor.types.associate_resource_response_element

AssociateResourcesResponseList: TypeAlias = list[
    "capo_billingconductor.types.associate_resource_response_element.AssociateResourceResponseElement"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssociateResourcesResponseList:
    import capo_billingconductor.types.associate_resource_response_element

    out: AssociateResourcesResponseList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_billingconductor.types.associate_resource_response_element._deserialize_json(
                item
            )
        )
    return out
