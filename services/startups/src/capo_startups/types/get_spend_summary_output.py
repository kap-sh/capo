"""Generated from Smithy shape ``com.amazonaws.startups#GetSpendSummaryOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_startups.types.currency_unit
    import capo_startups.types.iso8601_date
    import capo_startups.types.spend_summary_cost
    import capo_startups.types.spend_summary_credits
    import capo_startups.types.spend_summary_forecast


class GetSpendSummaryOutput(TypedDict, closed=True):
    currency_unit: "capo_startups.types.currency_unit.CurrencyUnit"
    """The unit that all currency values are expressed in"""
    as_of_date: "capo_startups.types.iso8601_date.Iso8601Date"
    """The UTC date all relative periods in this summary are calculated from. Month-relative values refer to the calendar month containing this date, while day-relative values cover the days before this date."""
    credits: "capo_startups.types.spend_summary_credits.SpendSummaryCredits"
    """Summary of credits for your account"""
    cost: "capo_startups.types.spend_summary_cost.SpendSummaryCost"
    """Summary of costs incurred for your account"""
    forecast: "capo_startups.types.spend_summary_forecast.SpendSummaryForecast"
    """Summary of forecasted costs for your account"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GetSpendSummaryOutput) -> dict:
    out: dict = {}
    import capo_startups.types.currency_unit

    out["currencyUnit"] = capo_startups.types.currency_unit.serialize_cbor(
        value["currency_unit"]
    )
    out["asOfDate"] = value["as_of_date"]
    import capo_startups.types.spend_summary_credits

    out["credits"] = capo_startups.types.spend_summary_credits.serialize_cbor(
        value["credits"]
    )
    import capo_startups.types.spend_summary_cost

    out["cost"] = capo_startups.types.spend_summary_cost.serialize_cbor(value["cost"])
    import capo_startups.types.spend_summary_forecast

    out["forecast"] = capo_startups.types.spend_summary_forecast.serialize_cbor(
        value["forecast"]
    )
    return out


def deserialize_cbor(data: dict) -> GetSpendSummaryOutput:
    out: GetSpendSummaryOutput = {}  # type: ignore[typeddict-item]
    if data.get("currencyUnit") is not None:
        import capo_startups.types.currency_unit

        out["currency_unit"] = capo_startups.types.currency_unit.deserialize_cbor(
            data["currencyUnit"]
        )
    else:
        import typing

        out["currency_unit"] = typing.cast(
            "capo_startups.types.currency_unit.CurrencyUnit", ""
        )
    if data.get("asOfDate") is not None:
        out["as_of_date"] = data["asOfDate"]
    else:
        out["as_of_date"] = ""
    if data.get("credits") is not None:
        import capo_startups.types.spend_summary_credits

        out["credits"] = capo_startups.types.spend_summary_credits.deserialize_cbor(
            data["credits"]
        )
    else:
        out["credits"] = {"$unknown": {"name": ""}}
    if data.get("cost") is not None:
        import capo_startups.types.spend_summary_cost

        out["cost"] = capo_startups.types.spend_summary_cost.deserialize_cbor(
            data["cost"]
        )
    else:
        out["cost"] = {"$unknown": {"name": ""}}
    if data.get("forecast") is not None:
        import capo_startups.types.spend_summary_forecast

        out["forecast"] = capo_startups.types.spend_summary_forecast.deserialize_cbor(
            data["forecast"]
        )
    else:
        out["forecast"] = {"$unknown": {"name": ""}}
    return out
