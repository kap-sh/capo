"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#UpdatePurchaseOrdersInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.purchase_orders


class UpdatePurchaseOrdersInput(TypedDict, closed=True):
    purchase_orders: "capo_marketplace_agreement.types.purchase_orders.PurchaseOrders"
    """<p>Contains information about purchase order associations.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: UpdatePurchaseOrdersInput) -> dict:
    out: dict = {}
    import capo_marketplace_agreement.types.purchase_orders

    out["purchaseOrders"] = (
        capo_marketplace_agreement.types.purchase_orders._serialize_aws_json_1_0(
            value["purchase_orders"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdatePurchaseOrdersInput) -> dict:
    out: dict = {}
    import capo_marketplace_agreement.types.purchase_orders

    out["purchaseOrders"] = (
        capo_marketplace_agreement.types.purchase_orders._serialize_cbor(
            value["purchase_orders"]
        )
    )
    return out
