"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#BuyerAgreementApprovalPolicySource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.buyer_agreement_approval_policy_id
    import capo_marketplace_agreement.types.buyer_agreement_approval_policy_revision
    import capo_marketplace_agreement.types.buyer_agreement_approval_policy_rules


class BuyerAgreementApprovalPolicySource(TypedDict, closed=True):
    approval_policy_id: "capo_marketplace_agreement.types.buyer_agreement_approval_policy_id.BuyerAgreementApprovalPolicyId"
    """<p>The identifier of the approval policy, a <code>ProcurementPolicy</code> entity in the AWS Marketplace Catalog API.</p>"""
    approval_policy_revision: NotRequired[
        "capo_marketplace_agreement.types.buyer_agreement_approval_policy_revision.BuyerAgreementApprovalPolicyRevision"
    ]
    """<p>The revision of the approval policy that was evaluated for the agreement request.</p>"""
    matched_rules: "capo_marketplace_agreement.types.buyer_agreement_approval_policy_rules.BuyerAgreementApprovalPolicyRules"
    """<p>The approval rules in the approval policy that matched the agreement request and require this approval plan.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: BuyerAgreementApprovalPolicySource) -> dict:
    out: dict = {}
    out["approvalPolicyId"] = value["approval_policy_id"]
    if "approval_policy_revision" in value:
        out["approvalPolicyRevision"] = value["approval_policy_revision"]
    import capo_marketplace_agreement.types.buyer_agreement_approval_policy_rules

    out["matchedRules"] = (
        capo_marketplace_agreement.types.buyer_agreement_approval_policy_rules.serialize_aws_json_1_0(
            value["matched_rules"]
        )
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> BuyerAgreementApprovalPolicySource:
    out: BuyerAgreementApprovalPolicySource = {}  # type: ignore[typeddict-item]
    if data.get("approvalPolicyId") is not None:
        out["approval_policy_id"] = data["approvalPolicyId"]
    else:
        out["approval_policy_id"] = ""
    if data.get("approvalPolicyRevision") is not None:
        out["approval_policy_revision"] = data["approvalPolicyRevision"]
    if data.get("matchedRules") is not None:
        import capo_marketplace_agreement.types.buyer_agreement_approval_policy_rules

        out["matched_rules"] = (
            capo_marketplace_agreement.types.buyer_agreement_approval_policy_rules.deserialize_aws_json_1_0(
                data["matchedRules"]
            )
        )
    else:
        out["matched_rules"] = []
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: BuyerAgreementApprovalPolicySource) -> dict:
    out: dict = {}
    out["approvalPolicyId"] = value["approval_policy_id"]
    if "approval_policy_revision" in value:
        out["approvalPolicyRevision"] = value["approval_policy_revision"]
    import capo_marketplace_agreement.types.buyer_agreement_approval_policy_rules

    out["matchedRules"] = (
        capo_marketplace_agreement.types.buyer_agreement_approval_policy_rules.serialize_cbor(
            value["matched_rules"]
        )
    )
    return out


def deserialize_cbor(data: dict) -> BuyerAgreementApprovalPolicySource:
    out: BuyerAgreementApprovalPolicySource = {}  # type: ignore[typeddict-item]
    if data.get("approvalPolicyId") is not None:
        out["approval_policy_id"] = data["approvalPolicyId"]
    else:
        out["approval_policy_id"] = ""
    if data.get("approvalPolicyRevision") is not None:
        out["approval_policy_revision"] = data["approvalPolicyRevision"]
    if data.get("matchedRules") is not None:
        import capo_marketplace_agreement.types.buyer_agreement_approval_policy_rules

        out["matched_rules"] = (
            capo_marketplace_agreement.types.buyer_agreement_approval_policy_rules.deserialize_cbor(
                data["matchedRules"]
            )
        )
    else:
        out["matched_rules"] = []
    return out
