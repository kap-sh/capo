"""Generated from Smithy shape ``com.amazonaws.guardduty#GetUsageStatisticsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.string
    import capo_guardduty.types.usage_statistics


class GetUsageStatisticsResponse(TypedDict, closed=True):
    usage_statistics: NotRequired[
        "capo_guardduty.types.usage_statistics.UsageStatistics"
    ]
    """<p>The usage statistics object. If a UsageStatisticType was provided, the objects representing other types will be null.</p>"""
    next_token: NotRequired["capo_guardduty.types.string.String"]
    """<p>The pagination parameter to be used on the next list operation to retrieve more items.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetUsageStatisticsResponse:
    out: GetUsageStatisticsResponse = {}  # type: ignore[typeddict-item]
    if data.get("usageStatistics") is not None:
        import capo_guardduty.types.usage_statistics

        out["usage_statistics"] = (
            capo_guardduty.types.usage_statistics._deserialize_json(
                data["usageStatistics"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
