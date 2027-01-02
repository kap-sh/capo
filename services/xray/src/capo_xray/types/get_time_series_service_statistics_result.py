"""Generated from Smithy shape ``com.amazonaws.xray#GetTimeSeriesServiceStatisticsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.boolean
    import capo_xray.types.string
    import capo_xray.types.time_series_service_statistics_list


class GetTimeSeriesServiceStatisticsResult(TypedDict, closed=True):
    time_series_service_statistics: NotRequired[
        "capo_xray.types.time_series_service_statistics_list.TimeSeriesServiceStatisticsList"
    ]
    """<p>The collection of statistics.</p>"""
    contains_old_group_versions: "capo_xray.types.boolean.Boolean"
    """<p>A flag indicating whether or not a group's filter expression has been consistent, or if a returned aggregation might show statistics from an older version of the group's filter expression.</p>"""
    next_token: NotRequired["capo_xray.types.string.String"]
    """<p>Pagination token.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetTimeSeriesServiceStatisticsResult:
    out: GetTimeSeriesServiceStatisticsResult = {}  # type: ignore[typeddict-item]
    if data.get("TimeSeriesServiceStatistics") is not None:
        import capo_xray.types.time_series_service_statistics_list

        out["time_series_service_statistics"] = (
            capo_xray.types.time_series_service_statistics_list._deserialize_json(
                data["TimeSeriesServiceStatistics"]
            )
        )
    if data.get("ContainsOldGroupVersions") is not None:
        out["contains_old_group_versions"] = data["ContainsOldGroupVersions"]
    else:
        out["contains_old_group_versions"] = False
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
