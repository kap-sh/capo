"""Generated from Smithy shape ``com.amazonaws.ec2#PriceScheduleSpecification``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.currency_code_values
    import capo_ec2.types.double
    import capo_ec2.types.long


class PriceScheduleSpecification(TypedDict, closed=True):
    term: NotRequired["capo_ec2.types.long.Long"]
    """<p>The number of months remaining in the reservation. For example, 2 is the second to the last month before the capacity reservation expires.</p>"""
    price: NotRequired["capo_ec2.types.double.Double"]
    """<p>The fixed price for the term.</p>"""
    currency_code: NotRequired["capo_ec2.types.currency_code_values.CurrencyCodeValues"]
    """<p>The currency for transacting the Reserved Instance resale. At this time, the only supported currency is <code>USD</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: PriceScheduleSpecification, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "term" in value:
        pairs.append((f"{key_prefix}Term", str(value["term"])))
    if "price" in value:
        pairs.append(
            (
                f"{key_prefix}Price",
                (
                    "NaN"
                    if value["price"] != value["price"]
                    else "Infinity"
                    if value["price"] == float("inf")
                    else "-Infinity"
                    if value["price"] == float("-inf")
                    else str(value["price"])
                ),
            )
        )
    if "currency_code" in value:
        import capo_ec2.types.currency_code_values

        capo_ec2.types.currency_code_values._serialize_ec2_query(
            value["currency_code"], pairs, f"{key_prefix}CurrencyCode"
        )
