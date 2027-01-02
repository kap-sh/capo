"""Generated from Smithy shape ``com.amazonaws.networkmanager#CustomerGatewayAssociationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_networkmanager.types.customer_gateway_association

CustomerGatewayAssociationList: TypeAlias = list[
    "capo_networkmanager.types.customer_gateway_association.CustomerGatewayAssociation"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CustomerGatewayAssociationList:
    import capo_networkmanager.types.customer_gateway_association

    out: CustomerGatewayAssociationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_networkmanager.types.customer_gateway_association._deserialize_json(
                item
            )
        )
    return out
