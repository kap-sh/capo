"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#VariablePaymentTerm``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.bounded_string
    import capo_marketplace_agreement.types.currency_code
    import capo_marketplace_agreement.types.payment_request_approval_strategy_list
    import capo_marketplace_agreement.types.term_id
    import capo_marketplace_agreement.types.unversioned_term_type
    import capo_marketplace_agreement.types.variable_payment_term_configuration


class VariablePaymentTerm(TypedDict, closed=True):
    type: NotRequired[
        "capo_marketplace_agreement.types.unversioned_term_type.UnversionedTermType"
    ]
    """<p>Type of the term.</p>"""
    id: NotRequired["capo_marketplace_agreement.types.term_id.TermId"]
    """<p>The unique identifier for the term.</p>"""
    currency_code: NotRequired[
        "capo_marketplace_agreement.types.currency_code.CurrencyCode"
    ]
    """<p>Defines the currency for the prices mentioned in the term.</p>"""
    max_total_charge_amount: NotRequired[
        "capo_marketplace_agreement.types.bounded_string.BoundedString"
    ]
    """<p>The maximum total amount that can be charged to the customer through variable payment requests under this term.</p>"""
    configuration: NotRequired[
        "capo_marketplace_agreement.types.variable_payment_term_configuration.VariablePaymentTermConfiguration"
    ]
    """<p>Additional parameters specified by the acceptor while accepting the term.</p>"""
    payment_request_approval_strategies: NotRequired[
        "capo_marketplace_agreement.types.payment_request_approval_strategy_list.PaymentRequestApprovalStrategyList"
    ]
    """<p>The payment request approval strategies that the proposer allows acceptors to select when accepting the term. Supported values are <code>AUTO_APPROVE_ON_EXPIRATION</code>, <code>WAIT_FOR_APPROVAL</code>, and <code>AUTO_APPROVE_ON_CREATION</code>.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> VariablePaymentTerm:
    out: VariablePaymentTerm = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        out["type"] = data["type"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("currencyCode") is not None:
        out["currency_code"] = data["currencyCode"]
    if data.get("maxTotalChargeAmount") is not None:
        out["max_total_charge_amount"] = data["maxTotalChargeAmount"]
    if data.get("configuration") is not None:
        import capo_marketplace_agreement.types.variable_payment_term_configuration

        out["configuration"] = (
            capo_marketplace_agreement.types.variable_payment_term_configuration._deserialize_aws_json_1_0(
                data["configuration"]
            )
        )
    if data.get("paymentRequestApprovalStrategies") is not None:
        import capo_marketplace_agreement.types.payment_request_approval_strategy_list

        out["payment_request_approval_strategies"] = (
            capo_marketplace_agreement.types.payment_request_approval_strategy_list._deserialize_aws_json_1_0(
                data["paymentRequestApprovalStrategies"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> VariablePaymentTerm:
    out: VariablePaymentTerm = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        out["type"] = data["type"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("currencyCode") is not None:
        out["currency_code"] = data["currencyCode"]
    if data.get("maxTotalChargeAmount") is not None:
        out["max_total_charge_amount"] = data["maxTotalChargeAmount"]
    if data.get("configuration") is not None:
        import capo_marketplace_agreement.types.variable_payment_term_configuration

        out["configuration"] = (
            capo_marketplace_agreement.types.variable_payment_term_configuration._deserialize_cbor(
                data["configuration"]
            )
        )
    if data.get("paymentRequestApprovalStrategies") is not None:
        import capo_marketplace_agreement.types.payment_request_approval_strategy_list

        out["payment_request_approval_strategies"] = (
            capo_marketplace_agreement.types.payment_request_approval_strategy_list._deserialize_cbor(
                data["paymentRequestApprovalStrategies"]
            )
        )
    return out
