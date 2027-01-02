"""Generated from Smithy shape ``com.amazonaws.guardduty#GetCoverageStatisticsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.coverage_statistics


class GetCoverageStatisticsResponse(TypedDict, closed=True):
    coverage_statistics: NotRequired[
        "capo_guardduty.types.coverage_statistics.CoverageStatistics"
    ]
    """<p>Represents the count aggregated by the <code>statusCode</code> and <code>resourceType</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetCoverageStatisticsResponse:
    out: GetCoverageStatisticsResponse = {}  # type: ignore[typeddict-item]
    if data.get("coverageStatistics") is not None:
        import capo_guardduty.types.coverage_statistics

        out["coverage_statistics"] = (
            capo_guardduty.types.coverage_statistics._deserialize_json(
                data["coverageStatistics"]
            )
        )
    return out
