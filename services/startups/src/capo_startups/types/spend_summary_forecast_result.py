"""Generated from Smithy shape ``com.amazonaws.startups#SpendSummaryForecastResult``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_startups.types.currency_amount


class SpendSummaryForecastResult(TypedDict, closed=True):
    current_month: "capo_startups.types.currency_amount.CurrencyAmount"
    """The total amount expected to be spent through the end of the current month"""
    next_month: "capo_startups.types.currency_amount.CurrencyAmount"
    """The total amount expected to be spent next month"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SpendSummaryForecastResult) -> dict:
    out: dict = {}
    out["currentMonth"] = value["current_month"]
    out["nextMonth"] = value["next_month"]
    return out


def deserialize_cbor(data: dict) -> SpendSummaryForecastResult:
    out: SpendSummaryForecastResult = {}  # type: ignore[typeddict-item]
    if data.get("currentMonth") is not None:
        out["current_month"] = data["currentMonth"]
    else:
        out["current_month"] = ""
    if data.get("nextMonth") is not None:
        out["next_month"] = data["nextMonth"]
    else:
        out["next_month"] = ""
    return out
