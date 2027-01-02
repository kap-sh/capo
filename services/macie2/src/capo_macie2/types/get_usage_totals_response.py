"""Generated from Smithy shape ``com.amazonaws.macie2#GetUsageTotalsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__list_of_usage_total
    import capo_macie2.types.time_range


class GetUsageTotalsResponse(TypedDict, closed=True):
    time_range: NotRequired["capo_macie2.types.time_range.TimeRange"]
    """<p>The inclusive time period that the usage data applies to. Possible values are: MONTH_TO_DATE, for the current calendar month to date; and, PAST_30_DAYS, for the preceding 30 days.</p>"""
    usage_totals: NotRequired[
        "capo_macie2.types.__list_of_usage_total.__listOfUsageTotal"
    ]
    """<p>An array of objects that contains the results of the query. Each object contains the data for a specific usage metric.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetUsageTotalsResponse:
    out: GetUsageTotalsResponse = {}  # type: ignore[typeddict-item]
    if data.get("timeRange") is not None:
        import capo_macie2.types.time_range

        out["time_range"] = capo_macie2.types.time_range._deserialize_json(
            data["timeRange"]
        )
    if data.get("usageTotals") is not None:
        import capo_macie2.types.__list_of_usage_total

        out["usage_totals"] = capo_macie2.types.__list_of_usage_total._deserialize_json(
            data["usageTotals"]
        )
    return out
