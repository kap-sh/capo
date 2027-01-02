"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#SendAgreementCancellationRequestInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.agreement_cancellation_request_description
    import capo_marketplace_agreement.types.agreement_cancellation_request_reason_code
    import capo_marketplace_agreement.types.agreement_id
    import capo_marketplace_agreement.types.client_token


class SendAgreementCancellationRequestInput(TypedDict, closed=True):
    agreement_id: "capo_marketplace_agreement.types.agreement_id.AgreementId"
    """<p>The unique identifier of the agreement for which the cancellation request is being submitted.</p>"""
    reason_code: "capo_marketplace_agreement.types.agreement_cancellation_request_reason_code.AgreementCancellationRequestReasonCode"
    """<p>The reason code for the cancellation request.</p>"""
    client_token: NotRequired[
        "capo_marketplace_agreement.types.client_token.ClientToken"
    ]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""
    description: NotRequired[
        "capo_marketplace_agreement.types.agreement_cancellation_request_description.AgreementCancellationRequestDescription"
    ]
    """<p>An optional detailed description of the cancellation reason (1-2000 characters).</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: SendAgreementCancellationRequestInput) -> dict:
    out: dict = {}
    out["agreementId"] = value["agreement_id"]
    import capo_marketplace_agreement.types.agreement_cancellation_request_reason_code

    out["reasonCode"] = (
        capo_marketplace_agreement.types.agreement_cancellation_request_reason_code._serialize_aws_json_1_0(
            value["reason_code"]
        )
    )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "description" in value:
        out["description"] = value["description"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SendAgreementCancellationRequestInput) -> dict:
    out: dict = {}
    out["agreementId"] = value["agreement_id"]
    import capo_marketplace_agreement.types.agreement_cancellation_request_reason_code

    out["reasonCode"] = (
        capo_marketplace_agreement.types.agreement_cancellation_request_reason_code._serialize_cbor(
            value["reason_code"]
        )
    )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "description" in value:
        out["description"] = value["description"]
    return out


def _redact_sensitive(value: SendAgreementCancellationRequestInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    return out
