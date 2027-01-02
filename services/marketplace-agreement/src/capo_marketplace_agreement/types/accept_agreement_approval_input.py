"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#AcceptAgreementApprovalInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.buyer_agreement_approval_approver_input


class AcceptAgreementApprovalInput(TypedDict, closed=True):
    buyer_agreement_approval_approver_input: NotRequired[
        "capo_marketplace_agreement.types.buyer_agreement_approval_approver_input.BuyerAgreementApprovalApproverInput"
    ]
    """<p>The approval decision for an agreement approval that the buyer's organization requires.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: AcceptAgreementApprovalInput) -> dict:
    out: dict = {}
    if "buyer_agreement_approval_approver_input" in value:
        import capo_marketplace_agreement.types.buyer_agreement_approval_approver_input

        out["buyerAgreementApprovalApproverInput"] = (
            capo_marketplace_agreement.types.buyer_agreement_approval_approver_input._serialize_aws_json_1_0(
                value["buyer_agreement_approval_approver_input"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AcceptAgreementApprovalInput) -> dict:
    out: dict = {}
    if "buyer_agreement_approval_approver_input" in value:
        import capo_marketplace_agreement.types.buyer_agreement_approval_approver_input

        out["buyerAgreementApprovalApproverInput"] = (
            capo_marketplace_agreement.types.buyer_agreement_approval_approver_input._serialize_cbor(
                value["buyer_agreement_approval_approver_input"]
            )
        )
    return out


def _redact_sensitive(value: AcceptAgreementApprovalInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "buyer_agreement_approval_approver_input" in value:
        import capo_marketplace_agreement.types.buyer_agreement_approval_approver_input

        out["buyer_agreement_approval_approver_input"] = (
            capo_marketplace_agreement.types.buyer_agreement_approval_approver_input._redact_sensitive(
                value["buyer_agreement_approval_approver_input"]
            )
        )
    return out
