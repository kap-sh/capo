"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#AssessmentCost``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.cost_currency


class AssessmentCost(TypedDict, closed=True):
    amount: NotRequired["float"]
    """<p>The cost amount for the assessment.</p>"""
    currency: NotRequired["capo_resiliencehubv2.types.cost_currency.CostCurrency"]
    """<p>The currency of the assessment cost.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssessmentCost:
    out: AssessmentCost = {}  # type: ignore[typeddict-item]
    if data.get("amount") is not None:
        out["amount"] = float(data["amount"])
    if data.get("currency") is not None:
        import capo_resiliencehubv2.types.cost_currency

        out["currency"] = capo_resiliencehubv2.types.cost_currency._deserialize_json(
            data["currency"]
        )
    return out
