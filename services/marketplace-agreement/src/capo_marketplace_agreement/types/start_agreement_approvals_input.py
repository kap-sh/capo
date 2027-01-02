"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#StartAgreementApprovalsInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.agreement_approval_plan_inputs
    import capo_marketplace_agreement.types.agreement_approval_purchase_orders
    import capo_marketplace_agreement.types.agreement_request_id


class StartAgreementApprovalsInput(TypedDict, closed=True):
    agreement_request_id: (
        "capo_marketplace_agreement.types.agreement_request_id.AgreementRequestId"
    )
    """<p>The unique identifier of the agreement request to start approvals for.</p>"""
    plan_inputs: "capo_marketplace_agreement.types.agreement_approval_plan_inputs.AgreementApprovalPlanInputs"
    """<p>The approval plans to start agreement approvals for.</p>"""
    purchase_orders: NotRequired[
        "capo_marketplace_agreement.types.agreement_approval_purchase_orders.AgreementApprovalPurchaseOrders"
    ]
    """<p>An optional list of purchase order references to associate with charges on the agreement request.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: StartAgreementApprovalsInput) -> dict:
    out: dict = {}
    out["agreementRequestId"] = value["agreement_request_id"]
    import capo_marketplace_agreement.types.agreement_approval_plan_inputs

    out["planInputs"] = (
        capo_marketplace_agreement.types.agreement_approval_plan_inputs._serialize_aws_json_1_0(
            value["plan_inputs"]
        )
    )
    if "purchase_orders" in value:
        import capo_marketplace_agreement.types.agreement_approval_purchase_orders

        out["purchaseOrders"] = (
            capo_marketplace_agreement.types.agreement_approval_purchase_orders._serialize_aws_json_1_0(
                value["purchase_orders"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: StartAgreementApprovalsInput) -> dict:
    out: dict = {}
    out["agreementRequestId"] = value["agreement_request_id"]
    import capo_marketplace_agreement.types.agreement_approval_plan_inputs

    out["planInputs"] = (
        capo_marketplace_agreement.types.agreement_approval_plan_inputs._serialize_cbor(
            value["plan_inputs"]
        )
    )
    if "purchase_orders" in value:
        import capo_marketplace_agreement.types.agreement_approval_purchase_orders

        out["purchaseOrders"] = (
            capo_marketplace_agreement.types.agreement_approval_purchase_orders._serialize_cbor(
                value["purchase_orders"]
            )
        )
    return out


def _redact_sensitive(value: StartAgreementApprovalsInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "plan_inputs" in value:
        import capo_marketplace_agreement.types.agreement_approval_plan_inputs

        out["plan_inputs"] = (
            capo_marketplace_agreement.types.agreement_approval_plan_inputs._redact_sensitive(
                value["plan_inputs"]
            )
        )
    return out
