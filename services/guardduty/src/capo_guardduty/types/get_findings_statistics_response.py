"""Generated from Smithy shape ``com.amazonaws.guardduty#GetFindingsStatisticsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.finding_statistics
    import capo_guardduty.types.string


class GetFindingsStatisticsResponse(TypedDict, closed=True):
    finding_statistics: NotRequired[
        "capo_guardduty.types.finding_statistics.FindingStatistics"
    ]
    """<p>The finding statistics object.</p>"""
    next_token: NotRequired["capo_guardduty.types.string.String"]
    """<p>The pagination parameter to be used on the next list operation to retrieve more items.</p> <p>This parameter is currently not supported.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetFindingsStatisticsResponse:
    out: GetFindingsStatisticsResponse = {}  # type: ignore[typeddict-item]
    if data.get("findingStatistics") is not None:
        import capo_guardduty.types.finding_statistics

        out["finding_statistics"] = (
            capo_guardduty.types.finding_statistics._deserialize_json(
                data["findingStatistics"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
