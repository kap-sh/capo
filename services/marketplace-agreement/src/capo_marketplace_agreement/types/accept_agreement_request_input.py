"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#AcceptAgreementRequestInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.agreement_request_id
    import capo_marketplace_agreement.types.purchase_orders


class AcceptAgreementRequestInput(TypedDict, closed=True):
    agreement_request_id: (
        "capo_marketplace_agreement.types.agreement_request_id.AgreementRequestId"
    )
    """<p>The unique identifier of the agreement request.</p>"""
    purchase_orders: NotRequired[
        "capo_marketplace_agreement.types.purchase_orders.PurchaseOrders"
    ]
    """<p>A list of purchase orders associated with accepting a marketplace agreement request.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: AcceptAgreementRequestInput) -> dict:
    out: dict = {}
    out["agreementRequestId"] = value["agreement_request_id"]
    if "purchase_orders" in value:
        import capo_marketplace_agreement.types.purchase_orders

        out["purchaseOrders"] = (
            capo_marketplace_agreement.types.purchase_orders._serialize_aws_json_1_0(
                value["purchase_orders"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AcceptAgreementRequestInput) -> dict:
    out: dict = {}
    out["agreementRequestId"] = value["agreement_request_id"]
    if "purchase_orders" in value:
        import capo_marketplace_agreement.types.purchase_orders

        out["purchaseOrders"] = (
            capo_marketplace_agreement.types.purchase_orders._serialize_cbor(
                value["purchase_orders"]
            )
        )
    return out
