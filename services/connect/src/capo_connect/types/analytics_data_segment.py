"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsDataSegment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.analytics_filter_search_criteria
    import capo_connect.types.analytics_segment_id
    import capo_connect.types.analytics_time_range_segment


class AnalyticsDataSegment(TypedDict, closed=True):
    id: NotRequired["capo_connect.types.analytics_segment_id.AnalyticsSegmentId"]
    """<p>The identifier of the data segment. Valid values: <code>Initial</code> | <code>Benchmark</code>.</p>"""
    time_range: NotRequired[
        "capo_connect.types.analytics_time_range_segment.AnalyticsTimeRangeSegment"
    ]
    """<p>The time range of the data segment.</p>"""
    filters: NotRequired[
        "capo_connect.types.analytics_filter_search_criteria.AnalyticsFilterSearchCriteria"
    ]
    """<p>The filters of the data segment.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AnalyticsDataSegment) -> dict:
    out: dict = {}
    if "id" in value:
        out["Id"] = value["id"]
    if "time_range" in value:
        import capo_connect.types.analytics_time_range_segment

        out["TimeRange"] = (
            capo_connect.types.analytics_time_range_segment._serialize_json(
                value["time_range"]
            )
        )
    if "filters" in value:
        import capo_connect.types.analytics_filter_search_criteria

        out["Filters"] = (
            capo_connect.types.analytics_filter_search_criteria._serialize_json(
                value["filters"]
            )
        )
    return out


def _deserialize_json(data: dict) -> AnalyticsDataSegment:
    out: AnalyticsDataSegment = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("TimeRange") is not None:
        import capo_connect.types.analytics_time_range_segment

        out["time_range"] = (
            capo_connect.types.analytics_time_range_segment._deserialize_json(
                data["TimeRange"]
            )
        )
    if data.get("Filters") is not None:
        import capo_connect.types.analytics_filter_search_criteria

        out["filters"] = (
            capo_connect.types.analytics_filter_search_criteria._deserialize_json(
                data["Filters"]
            )
        )
    return out
