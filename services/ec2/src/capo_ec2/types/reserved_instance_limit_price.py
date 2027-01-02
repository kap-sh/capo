"""Generated from Smithy shape ``com.amazonaws.ec2#ReservedInstanceLimitPrice``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.currency_code_values
    import capo_ec2.types.double


class ReservedInstanceLimitPrice(TypedDict, closed=True):
    amount: NotRequired["capo_ec2.types.double.Double"]
    """<p>Used for Reserved Instance Marketplace offerings. Specifies the limit price on the total order (instanceCount * price).</p>"""
    currency_code: NotRequired["capo_ec2.types.currency_code_values.CurrencyCodeValues"]
    """<p>The currency in which the <code>limitPrice</code> amount is specified. At this time, the only supported currency is <code>USD</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ReservedInstanceLimitPrice, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "amount" in value:
        pairs.append(
            (
                f"{key_prefix}Amount",
                (
                    "NaN"
                    if value["amount"] != value["amount"]
                    else "Infinity"
                    if value["amount"] == float("inf")
                    else "-Infinity"
                    if value["amount"] == float("-inf")
                    else str(value["amount"])
                ),
            )
        )
    if "currency_code" in value:
        import capo_ec2.types.currency_code_values

        capo_ec2.types.currency_code_values._serialize_ec2_query(
            value["currency_code"], pairs, f"{key_prefix}CurrencyCode"
        )
