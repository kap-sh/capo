"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#BuyerAgreementApprovalPolicyRules``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.buyer_agreement_approval_policy_rule

BuyerAgreementApprovalPolicyRules: TypeAlias = list[
    "capo_marketplace_agreement.types.buyer_agreement_approval_policy_rule.BuyerAgreementApprovalPolicyRule"
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: BuyerAgreementApprovalPolicyRules) -> list:
    import capo_marketplace_agreement.types.buyer_agreement_approval_policy_rule

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_agreement.types.buyer_agreement_approval_policy_rule.serialize_aws_json_1_0(
                item
            )
        )
    return out


def deserialize_aws_json_1_0(data: list) -> BuyerAgreementApprovalPolicyRules:
    import capo_marketplace_agreement.types.buyer_agreement_approval_policy_rule

    out: BuyerAgreementApprovalPolicyRules = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.buyer_agreement_approval_policy_rule.deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: BuyerAgreementApprovalPolicyRules) -> list:
    import capo_marketplace_agreement.types.buyer_agreement_approval_policy_rule

    out: list = []
    for item in value:
        out.append(
            capo_marketplace_agreement.types.buyer_agreement_approval_policy_rule.serialize_cbor(
                item
            )
        )
    return out


def deserialize_cbor(data: list) -> BuyerAgreementApprovalPolicyRules:
    import capo_marketplace_agreement.types.buyer_agreement_approval_policy_rule

    out: BuyerAgreementApprovalPolicyRules = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.buyer_agreement_approval_policy_rule.deserialize_cbor(
                item
            )
        )
    return out
