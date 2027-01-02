"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#GetAgreementCancellationRequestInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.agreement_cancellation_request_id
    import capo_marketplace_agreement.types.agreement_id


class GetAgreementCancellationRequestInput(TypedDict, closed=True):
    agreement_cancellation_request_id: "capo_marketplace_agreement.types.agreement_cancellation_request_id.AgreementCancellationRequestId"
    """<p>The unique identifier of the cancellation request.</p>"""
    agreement_id: "capo_marketplace_agreement.types.agreement_id.AgreementId"
    """<p>The unique identifier of the agreement associated with the cancellation request.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GetAgreementCancellationRequestInput) -> dict:
    out: dict = {}
    out["agreementCancellationRequestId"] = value["agreement_cancellation_request_id"]
    out["agreementId"] = value["agreement_id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetAgreementCancellationRequestInput) -> dict:
    out: dict = {}
    out["agreementCancellationRequestId"] = value["agreement_cancellation_request_id"]
    out["agreementId"] = value["agreement_id"]
    return out
