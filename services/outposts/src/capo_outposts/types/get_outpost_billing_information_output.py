"""Generated from Smithy shape ``com.amazonaws.outposts#GetOutpostBillingInformationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.payment_option
    import capo_outposts.types.payment_term
    import capo_outposts.types.string
    import capo_outposts.types.subscription_list
    import capo_outposts.types.token


class GetOutpostBillingInformationOutput(TypedDict, closed=True):
    next_token: NotRequired["capo_outposts.types.token.Token"]
    subscriptions: NotRequired["capo_outposts.types.subscription_list.SubscriptionList"]
    """<p>The subscription details for the specified Outpost.</p>"""
    contract_end_date: NotRequired["capo_outposts.types.string.String"]
    """<p>The date the current contract term ends for the specified Outpost. You must start the renewal or decommission process at least 5 business days before the current term for your Amazon Web Services Outposts ends. Failing to complete these steps at least 5 business days before the current term ends might result in unanticipated charges.</p>"""
    payment_term: NotRequired["capo_outposts.types.payment_term.PaymentTerm"]
    """<p>The payment term.</p>"""
    payment_option: NotRequired["capo_outposts.types.payment_option.PaymentOption"]
    """<p>The payment option.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetOutpostBillingInformationOutput:
    out: GetOutpostBillingInformationOutput = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("Subscriptions") is not None:
        import capo_outposts.types.subscription_list

        out["subscriptions"] = capo_outposts.types.subscription_list._deserialize_json(
            data["Subscriptions"]
        )
    if data.get("ContractEndDate") is not None:
        out["contract_end_date"] = data["ContractEndDate"]
    if data.get("PaymentTerm") is not None:
        import capo_outposts.types.payment_term

        out["payment_term"] = capo_outposts.types.payment_term._deserialize_json(
            data["PaymentTerm"]
        )
    if data.get("PaymentOption") is not None:
        import capo_outposts.types.payment_option

        out["payment_option"] = capo_outposts.types.payment_option._deserialize_json(
            data["PaymentOption"]
        )
    return out
