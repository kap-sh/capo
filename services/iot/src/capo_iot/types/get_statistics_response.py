"""Generated from Smithy shape ``com.amazonaws.iot#GetStatisticsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.statistics


class GetStatisticsResponse(TypedDict, closed=True):
    statistics: NotRequired["capo_iot.types.statistics.Statistics"]
    """<p>The statistics returned by the Fleet Indexing service based on the query and aggregation field.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetStatisticsResponse:
    out: GetStatisticsResponse = {}  # type: ignore[typeddict-item]
    if data.get("statistics") is not None:
        import capo_iot.types.statistics

        out["statistics"] = capo_iot.types.statistics._deserialize_json(
            data["statistics"]
        )
    return out
