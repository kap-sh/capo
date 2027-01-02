"""Generated from Smithy shape ``com.amazonaws.networkmanager#AssociateCustomerGatewayResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.customer_gateway_association


class AssociateCustomerGatewayResponse(TypedDict, closed=True):
    customer_gateway_association: NotRequired[
        "capo_networkmanager.types.customer_gateway_association.CustomerGatewayAssociation"
    ]
    """<p>The customer gateway association.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssociateCustomerGatewayResponse:
    out: AssociateCustomerGatewayResponse = {}  # type: ignore[typeddict-item]
    if data.get("CustomerGatewayAssociation") is not None:
        import capo_networkmanager.types.customer_gateway_association

        out["customer_gateway_association"] = (
            capo_networkmanager.types.customer_gateway_association._deserialize_json(
                data["CustomerGatewayAssociation"]
            )
        )
    return out
