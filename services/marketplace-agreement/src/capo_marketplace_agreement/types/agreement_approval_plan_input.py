"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#AgreementApprovalPlanInput``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_marketplace_agreement.errors import SerializationError
from capo_marketplace_agreement.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.buyer_agreement_approval_plan_input


class AgreementApprovalPlanInputBuyerAgreementApprovalPlanInputMember(
    TypedDict, closed=True
):
    buyerAgreementApprovalPlanInput: "capo_marketplace_agreement.types.buyer_agreement_approval_plan_input.BuyerAgreementApprovalPlanInput"


AgreementApprovalPlanInput: TypeAlias = (
    AgreementApprovalPlanInputBuyerAgreementApprovalPlanInputMember | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: AgreementApprovalPlanInput) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"AgreementApprovalPlanInput: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "buyerAgreementApprovalPlanInput" in value:
        import capo_marketplace_agreement.types.buyer_agreement_approval_plan_input

        return {
            "buyerAgreementApprovalPlanInput": capo_marketplace_agreement.types.buyer_agreement_approval_plan_input._serialize_aws_json_1_0(
                value["buyerAgreementApprovalPlanInput"]
            )
        }
    else:
        raise SerializationError("AgreementApprovalPlanInput: no variant present")


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AgreementApprovalPlanInput) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"AgreementApprovalPlanInput: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "buyerAgreementApprovalPlanInput" in value:
        import capo_marketplace_agreement.types.buyer_agreement_approval_plan_input

        return {
            "buyerAgreementApprovalPlanInput": capo_marketplace_agreement.types.buyer_agreement_approval_plan_input._serialize_cbor(
                value["buyerAgreementApprovalPlanInput"]
            )
        }
    else:
        raise SerializationError("AgreementApprovalPlanInput: no variant present")


def _redact_sensitive(value: AgreementApprovalPlanInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "buyerAgreementApprovalPlanInput" in value:
        import capo_marketplace_agreement.types.buyer_agreement_approval_plan_input

        out["buyerAgreementApprovalPlanInput"] = (
            capo_marketplace_agreement.types.buyer_agreement_approval_plan_input._redact_sensitive(
                value["buyerAgreementApprovalPlanInput"]
            )
        )
    return out
