"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#AwsProductInsights``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.amount_map
    import capo_partnercentral_selling.types.aws_products_list
    import capo_partnercentral_selling.types.currency_code
    import capo_partnercentral_selling.types.monetary_amount
    import capo_partnercentral_selling.types.payment_frequency


class AwsProductInsights(TypedDict, closed=True):
    currency_code: "capo_partnercentral_selling.types.currency_code.CurrencyCode"
    """<p>ISO 4217 currency code. Supported values are <code>USD</code> and <code>EUR</code>. Returns <code>EUR</code> when the opportunity is in the <code>aws-eusc</code> (AWS European Sovereign Cloud) partition.</p>"""
    frequency: "capo_partnercentral_selling.types.payment_frequency.PaymentFrequency"
    """<p>Time period for spend amounts.</p>"""
    total_amount: NotRequired[
        "capo_partnercentral_selling.types.monetary_amount.MonetaryAmount"
    ]
    """<p>Total estimated spend for this source before optimizations.</p>"""
    total_optimized_amount: NotRequired[
        "capo_partnercentral_selling.types.monetary_amount.MonetaryAmount"
    ]
    """<p>Total estimated spend after applying recommended optimizations.</p>"""
    total_potential_savings_amount: NotRequired[
        "capo_partnercentral_selling.types.monetary_amount.MonetaryAmount"
    ]
    """<p>Quantified savings achievable through implementing optimizations.</p>"""
    total_amount_by_category: "capo_partnercentral_selling.types.amount_map.AmountMap"
    """<p>Spend amounts mapped to AWS programs and modernization pathways.</p>"""
    aws_products: "capo_partnercentral_selling.types.aws_products_list.AwsProductsList"
    """<p>Product-level details including costs and optimization recommendations.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> AwsProductInsights:
    out: AwsProductInsights = {}  # type: ignore[typeddict-item]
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
    if data.get("Frequency") is not None:
        import capo_partnercentral_selling.types.payment_frequency

        out["frequency"] = (
            capo_partnercentral_selling.types.payment_frequency._deserialize_aws_json_1_0(
                data["Frequency"]
            )
        )
    else:
        import typing

        out["frequency"] = typing.cast(
            "capo_partnercentral_selling.types.payment_frequency.PaymentFrequency", ""
        )
    if data.get("TotalAmount") is not None:
        out["total_amount"] = data["TotalAmount"]
    if data.get("TotalOptimizedAmount") is not None:
        out["total_optimized_amount"] = data["TotalOptimizedAmount"]
    if data.get("TotalPotentialSavingsAmount") is not None:
        out["total_potential_savings_amount"] = data["TotalPotentialSavingsAmount"]
    if data.get("TotalAmountByCategory") is not None:
        import capo_partnercentral_selling.types.amount_map

        out["total_amount_by_category"] = (
            capo_partnercentral_selling.types.amount_map._deserialize_aws_json_1_0(
                data["TotalAmountByCategory"]
            )
        )
    else:
        out["total_amount_by_category"] = {}
    if data.get("AwsProducts") is not None:
        import capo_partnercentral_selling.types.aws_products_list

        out["aws_products"] = (
            capo_partnercentral_selling.types.aws_products_list._deserialize_aws_json_1_0(
                data["AwsProducts"]
            )
        )
    else:
        out["aws_products"] = []
    return out


def _redact_sensitive(value: AwsProductInsights) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "currency_code" in value:
        out["currency_code"] = "*** Sensitive Data Redacted ***"
    if "total_amount" in value:
        out["total_amount"] = "*** Sensitive Data Redacted ***"
    if "total_optimized_amount" in value:
        out["total_optimized_amount"] = "*** Sensitive Data Redacted ***"
    if "total_potential_savings_amount" in value:
        out["total_potential_savings_amount"] = "*** Sensitive Data Redacted ***"
    if "total_amount_by_category" in value:
        import capo_partnercentral_selling.types.amount_map

        out["total_amount_by_category"] = (
            capo_partnercentral_selling.types.amount_map._redact_sensitive(
                value["total_amount_by_category"]
            )
        )
    if "aws_products" in value:
        import capo_partnercentral_selling.types.aws_products_list

        out["aws_products"] = (
            capo_partnercentral_selling.types.aws_products_list._redact_sensitive(
                value["aws_products"]
            )
        )
    return out
