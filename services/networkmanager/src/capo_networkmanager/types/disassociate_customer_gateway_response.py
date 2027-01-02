"""Generated from Smithy shape ``com.amazonaws.networkmanager#DisassociateCustomerGatewayResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.customer_gateway_association


class DisassociateCustomerGatewayResponse(TypedDict, closed=True):
    customer_gateway_association: NotRequired[
        "capo_networkmanager.types.customer_gateway_association.CustomerGatewayAssociation"
    ]
    """<p>Information about the customer gateway association.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DisassociateCustomerGatewayResponse:
    out: DisassociateCustomerGatewayResponse = {}  # type: ignore[typeddict-item]
    if data.get("CustomerGatewayAssociation") is not None:
        import capo_networkmanager.types.customer_gateway_association

        out["customer_gateway_association"] = (
            capo_networkmanager.types.customer_gateway_association._deserialize_json(
                data["CustomerGatewayAssociation"]
            )
        )
    return out
