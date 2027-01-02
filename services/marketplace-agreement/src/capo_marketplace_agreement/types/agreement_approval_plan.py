"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#AgreementApprovalPlan``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_marketplace_agreement.errors import DeserializationError
from capo_marketplace_agreement.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.buyer_agreement_approval_plan


class AgreementApprovalPlanBuyerAgreementApprovalPlanMember(TypedDict, closed=True):
    buyerAgreementApprovalPlan: "capo_marketplace_agreement.types.buyer_agreement_approval_plan.BuyerAgreementApprovalPlan"


AgreementApprovalPlan: TypeAlias = (
    AgreementApprovalPlanBuyerAgreementApprovalPlanMember | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> AgreementApprovalPlan:
    if data.get("buyerAgreementApprovalPlan") is not None:
        import capo_marketplace_agreement.types.buyer_agreement_approval_plan

        return {
            "buyerAgreementApprovalPlan": capo_marketplace_agreement.types.buyer_agreement_approval_plan._deserialize_aws_json_1_0(
                data["buyerAgreementApprovalPlan"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("AgreementApprovalPlan: no recognized variant key")


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> AgreementApprovalPlan:
    if data.get("buyerAgreementApprovalPlan") is not None:
        import capo_marketplace_agreement.types.buyer_agreement_approval_plan

        return {
            "buyerAgreementApprovalPlan": capo_marketplace_agreement.types.buyer_agreement_approval_plan._deserialize_cbor(
                data["buyerAgreementApprovalPlan"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("AgreementApprovalPlan: no recognized variant key")


def _redact_sensitive(value: AgreementApprovalPlan) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "buyerAgreementApprovalPlan" in value:
        import capo_marketplace_agreement.types.buyer_agreement_approval_plan

        out["buyerAgreementApprovalPlan"] = (
            capo_marketplace_agreement.types.buyer_agreement_approval_plan._redact_sensitive(
                value["buyerAgreementApprovalPlan"]
            )
        )
    return out
