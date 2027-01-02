"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#BuyerAgreementApprovalPlanGroups``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.buyer_agreement_approval_plan_group

BuyerAgreementApprovalPlanGroups: TypeAlias = list[
    "capo_marketplace_agreement.types.buyer_agreement_approval_plan_group.BuyerAgreementApprovalPlanGroup"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> BuyerAgreementApprovalPlanGroups:
    import capo_marketplace_agreement.types.buyer_agreement_approval_plan_group

    out: BuyerAgreementApprovalPlanGroups = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.buyer_agreement_approval_plan_group._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> BuyerAgreementApprovalPlanGroups:
    import capo_marketplace_agreement.types.buyer_agreement_approval_plan_group

    out: BuyerAgreementApprovalPlanGroups = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.buyer_agreement_approval_plan_group._deserialize_cbor(
                item
            )
        )
    return out


def _redact_sensitive(value: BuyerAgreementApprovalPlanGroups) -> list[Any]:
    import capo_marketplace_agreement.types.buyer_agreement_approval_plan_group

    return [
        capo_marketplace_agreement.types.buyer_agreement_approval_plan_group._redact_sensitive(
            item
        )
        for item in value
    ]
