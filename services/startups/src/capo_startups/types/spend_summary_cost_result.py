"""Generated from Smithy shape ``com.amazonaws.startups#SpendSummaryCostResult``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_startups.types.currency_amount
    import capo_startups.types.spend_summary_cost_breakdown
    import capo_startups.types.spend_summary_cost_breakdown_services


class SpendSummaryCostResult(TypedDict, closed=True):
    last_month: "capo_startups.types.currency_amount.CurrencyAmount"
    """The total amount spent last month"""
    last_thirty_day_average: "capo_startups.types.currency_amount.CurrencyAmount"
    """Average daily amount for the last 30 days"""
    last_thirty_day_service_breakdown: "capo_startups.types.spend_summary_cost_breakdown_services.SpendSummaryCostBreakdownServices"
    """Breakdown of the last 30 days of cost by service"""
    month_to_date: "capo_startups.types.currency_amount.CurrencyAmount"
    """The total amount spent so far this month"""
    weekly_breakdown: (
        "capo_startups.types.spend_summary_cost_breakdown.SpendSummaryCostBreakdown"
    )
    """Breakdown of the last 4 weeks of cost"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SpendSummaryCostResult) -> dict:
    out: dict = {}
    out["lastMonth"] = value["last_month"]
    out["lastThirtyDayAverage"] = value["last_thirty_day_average"]
    import capo_startups.types.spend_summary_cost_breakdown_services

    out["lastThirtyDayServiceBreakdown"] = (
        capo_startups.types.spend_summary_cost_breakdown_services.serialize_cbor(
            value["last_thirty_day_service_breakdown"]
        )
    )
    out["monthToDate"] = value["month_to_date"]
    import capo_startups.types.spend_summary_cost_breakdown

    out["weeklyBreakdown"] = (
        capo_startups.types.spend_summary_cost_breakdown.serialize_cbor(
            value["weekly_breakdown"]
        )
    )
    return out


def deserialize_cbor(data: dict) -> SpendSummaryCostResult:
    out: SpendSummaryCostResult = {}  # type: ignore[typeddict-item]
    if data.get("lastMonth") is not None:
        out["last_month"] = data["lastMonth"]
    else:
        out["last_month"] = ""
    if data.get("lastThirtyDayAverage") is not None:
        out["last_thirty_day_average"] = data["lastThirtyDayAverage"]
    else:
        out["last_thirty_day_average"] = ""
    if data.get("lastThirtyDayServiceBreakdown") is not None:
        import capo_startups.types.spend_summary_cost_breakdown_services

        out["last_thirty_day_service_breakdown"] = (
            capo_startups.types.spend_summary_cost_breakdown_services.deserialize_cbor(
                data["lastThirtyDayServiceBreakdown"]
            )
        )
    else:
        out["last_thirty_day_service_breakdown"] = {}
    if data.get("monthToDate") is not None:
        out["month_to_date"] = data["monthToDate"]
    else:
        out["month_to_date"] = ""
    if data.get("weeklyBreakdown") is not None:
        import capo_startups.types.spend_summary_cost_breakdown

        out["weekly_breakdown"] = (
            capo_startups.types.spend_summary_cost_breakdown.deserialize_cbor(
                data["weeklyBreakdown"]
            )
        )
    else:
        out["weekly_breakdown"] = []
    return out
