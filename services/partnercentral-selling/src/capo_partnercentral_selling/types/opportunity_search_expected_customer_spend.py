"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#OpportunitySearchExpectedCustomerSpend``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.amount
    import capo_partnercentral_selling.types.currency_code


class OpportunitySearchExpectedCustomerSpend(TypedDict, closed=True):
    amount: NotRequired["capo_partnercentral_selling.types.amount.Amount"]
    """<p>The estimated monthly recurring revenue amount.</p>"""
    currency_code: "capo_partnercentral_selling.types.currency_code.CurrencyCode"
    """<p>The currency of the estimated amount, in ISO 4217 format.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: OpportunitySearchExpectedCustomerSpend) -> dict:
    out: dict = {}
    if "amount" in value:
        out["Amount"] = value["amount"]
    import capo_partnercentral_selling.types.currency_code

    out["CurrencyCode"] = (
        capo_partnercentral_selling.types.currency_code.serialize_aws_json_1_0(
            value["currency_code"]
        )
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> OpportunitySearchExpectedCustomerSpend:
    out: OpportunitySearchExpectedCustomerSpend = {}  # type: ignore[typeddict-item]
    if data.get("Amount") is not None:
        out["amount"] = data["Amount"]
    if data.get("CurrencyCode") is not None:
        import capo_partnercentral_selling.types.currency_code

        out["currency_code"] = (
            capo_partnercentral_selling.types.currency_code.deserialize_aws_json_1_0(
                data["CurrencyCode"]
            )
        )
    else:
        import typing

        out["currency_code"] = typing.cast(
            "capo_partnercentral_selling.types.currency_code.CurrencyCode", ""
        )
    return out


def redact_sensitive(value: OpportunitySearchExpectedCustomerSpend) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "amount" in value:
        out["amount"] = "*** Sensitive Data Redacted ***"
    if "currency_code" in value:
        out["currency_code"] = "*** Sensitive Data Redacted ***"
    return out
