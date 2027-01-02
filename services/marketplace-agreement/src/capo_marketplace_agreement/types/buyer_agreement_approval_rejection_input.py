"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#BuyerAgreementApprovalRejectionInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.agreement_approval_id
    import capo_marketplace_agreement.types.agreement_approval_note
    import capo_marketplace_agreement.types.approver_outcome_id


class BuyerAgreementApprovalRejectionInput(TypedDict, closed=True):
    agreement_approval_id: (
        "capo_marketplace_agreement.types.agreement_approval_id.AgreementApprovalId"
    )
    """<p>The unique identifier of the agreement approval to reject.</p>"""
    note: (
        "capo_marketplace_agreement.types.agreement_approval_note.AgreementApprovalNote"
    )
    """<p>The reason for the rejection.</p>"""
    approver_outcome_id_to_override: NotRequired[
        "capo_marketplace_agreement.types.approver_outcome_id.ApproverOutcomeId"
    ]
    """<p>The <code>approverOutcomeId</code> of the approver to decide on behalf of. You must be the management account or a delegated administrator of your AWS organization to set this field. Use <code>GetAgreementApproval</code> to retrieve the <code>approverOutcomeId</code> of each approver.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: BuyerAgreementApprovalRejectionInput) -> dict:
    out: dict = {}
    out["agreementApprovalId"] = value["agreement_approval_id"]
    out["note"] = value["note"]
    if "approver_outcome_id_to_override" in value:
        out["approverOutcomeIdToOverride"] = value["approver_outcome_id_to_override"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: BuyerAgreementApprovalRejectionInput) -> dict:
    out: dict = {}
    out["agreementApprovalId"] = value["agreement_approval_id"]
    out["note"] = value["note"]
    if "approver_outcome_id_to_override" in value:
        out["approverOutcomeIdToOverride"] = value["approver_outcome_id_to_override"]
    return out


def _redact_sensitive(value: BuyerAgreementApprovalRejectionInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "note" in value:
        out["note"] = "*** Sensitive Data Redacted ***"
    return out
