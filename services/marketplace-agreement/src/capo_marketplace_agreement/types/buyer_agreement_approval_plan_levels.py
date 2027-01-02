"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#BuyerAgreementApprovalPlanLevels``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.buyer_agreement_approval_plan_level

BuyerAgreementApprovalPlanLevels: TypeAlias = list[
    "capo_marketplace_agreement.types.buyer_agreement_approval_plan_level.BuyerAgreementApprovalPlanLevel"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> BuyerAgreementApprovalPlanLevels:
    import capo_marketplace_agreement.types.buyer_agreement_approval_plan_level

    out: BuyerAgreementApprovalPlanLevels = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.buyer_agreement_approval_plan_level._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> BuyerAgreementApprovalPlanLevels:
    import capo_marketplace_agreement.types.buyer_agreement_approval_plan_level

    out: BuyerAgreementApprovalPlanLevels = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_marketplace_agreement.types.buyer_agreement_approval_plan_level._deserialize_cbor(
                item
            )
        )
    return out


def _redact_sensitive(value: BuyerAgreementApprovalPlanLevels) -> list[Any]:
    import capo_marketplace_agreement.types.buyer_agreement_approval_plan_level

    return [
        capo_marketplace_agreement.types.buyer_agreement_approval_plan_level._redact_sensitive(
            item
        )
        for item in value
    ]
