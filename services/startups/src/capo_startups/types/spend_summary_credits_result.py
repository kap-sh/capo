"""Generated from Smithy shape ``com.amazonaws.startups#SpendSummaryCreditsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_startups.types.currency_amount
    import capo_startups.types.iso8601_date


class SpendSummaryCreditsResult(TypedDict, closed=True):
    balance: "capo_startups.types.currency_amount.CurrencyAmount"
    """Total credit balance"""
    estimated_exhaustion_date: NotRequired[
        "capo_startups.types.iso8601_date.Iso8601Date"
    ]
    """Projected exhaustion date based on current balance and forecasted costs"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SpendSummaryCreditsResult) -> dict:
    out: dict = {}
    out["balance"] = value["balance"]
    if "estimated_exhaustion_date" in value:
        out["estimatedExhaustionDate"] = value["estimated_exhaustion_date"]
    return out


def deserialize_cbor(data: dict) -> SpendSummaryCreditsResult:
    out: SpendSummaryCreditsResult = {}  # type: ignore[typeddict-item]
    if data.get("balance") is not None:
        out["balance"] = data["balance"]
    else:
        out["balance"] = ""
    if data.get("estimatedExhaustionDate") is not None:
        out["estimated_exhaustion_date"] = data["estimatedExhaustionDate"]
    return out
