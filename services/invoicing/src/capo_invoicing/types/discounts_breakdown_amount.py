"""Generated from Smithy shape ``com.amazonaws.invoicing#DiscountsBreakdownAmount``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_invoicing.types.basic_string


class DiscountsBreakdownAmount(TypedDict, closed=True):
    description: NotRequired["capo_invoicing.types.basic_string.BasicString"]
    """<p> The list of discounts information. </p>"""
    amount: NotRequired["capo_invoicing.types.basic_string.BasicString"]
    """<p>The discounted amount. </p>"""
    rate: NotRequired["capo_invoicing.types.basic_string.BasicString"]
    """<p> The details for the discount rate.. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DiscountsBreakdownAmount:
    out: DiscountsBreakdownAmount = {}  # type: ignore[typeddict-item]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Amount") is not None:
        out["amount"] = data["Amount"]
    if data.get("Rate") is not None:
        out["rate"] = data["Rate"]
    return out
