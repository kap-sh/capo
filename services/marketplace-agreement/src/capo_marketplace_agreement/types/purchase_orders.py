"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#PurchaseOrders``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.purchase_order

PurchaseOrders: TypeAlias = list[
    "capo_marketplace_agreement.types.purchase_order.PurchaseOrder"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: PurchaseOrders) -> list:
    import capo_marketplace_agreement.types.purchase_order

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_agreement.types.purchase_order._serialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: PurchaseOrders) -> list:
    import capo_marketplace_agreement.types.purchase_order

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_agreement.types.purchase_order._serialize_cbor(item)
        )
    return out
