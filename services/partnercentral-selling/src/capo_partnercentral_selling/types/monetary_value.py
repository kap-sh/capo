"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#MonetaryValue``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.currency_code


class MonetaryValue(TypedDict, closed=True):
    amount: "str"
    """<p>Specifies the payment amount.</p>"""
    currency_code: "capo_partnercentral_selling.types.currency_code.CurrencyCode"
    """<p>Specifies the payment currency. Accepted values are <code>USD</code> (US Dollars) and <code>EUR</code> (Euros). If the AWS Partition is <code>aws-eusc</code> (AWS European Sovereign Cloud), the currency code must be <code>EUR</code>.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: MonetaryValue) -> dict:
    out: dict = {}
    out["Amount"] = value["amount"]
    import capo_partnercentral_selling.types.currency_code

    out["CurrencyCode"] = (
        capo_partnercentral_selling.types.currency_code._serialize_aws_json_1_0(
            value["currency_code"]
        )
    )
    return out


def _deserialize_aws_json_1_0(data: dict) -> MonetaryValue:
    out: MonetaryValue = {}  # type: ignore[typeddict-item]
    if data.get("Amount") is not None:
        out["amount"] = data["Amount"]
    else:
        out["amount"] = ""
    if data.get("CurrencyCode") is not None:
        import capo_partnercentral_selling.types.currency_code

        out["currency_code"] = (
            capo_partnercentral_selling.types.currency_code._deserialize_aws_json_1_0(
                data["CurrencyCode"]
            )
        )
    else:
        import typing

        out["currency_code"] = typing.cast(
            "capo_partnercentral_selling.types.currency_code.CurrencyCode", ""
        )
    return out


def _redact_sensitive(value: MonetaryValue) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "currency_code" in value:
        out["currency_code"] = "*** Sensitive Data Redacted ***"
    return out
