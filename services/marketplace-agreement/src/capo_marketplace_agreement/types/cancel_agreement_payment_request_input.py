"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#CancelAgreementPaymentRequestInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.agreement_id
    import capo_marketplace_agreement.types.payment_request_id


class CancelAgreementPaymentRequestInput(TypedDict, closed=True):
    payment_request_id: (
        "capo_marketplace_agreement.types.payment_request_id.PaymentRequestId"
    )
    """<p>The unique identifier of the payment request to cancel.</p>"""
    agreement_id: "capo_marketplace_agreement.types.agreement_id.AgreementId"
    """<p>The unique identifier of the agreement associated with the payment request.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CancelAgreementPaymentRequestInput) -> dict:
    out: dict = {}
    out["paymentRequestId"] = value["payment_request_id"]
    out["agreementId"] = value["agreement_id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CancelAgreementPaymentRequestInput) -> dict:
    out: dict = {}
    out["paymentRequestId"] = value["payment_request_id"]
    out["agreementId"] = value["agreement_id"]
    return out
