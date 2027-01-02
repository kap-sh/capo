"""Generated from Smithy shape ``com.amazonaws.deadline#StartSessionsStatisticsAggregationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.farm_id
    import capo_deadline.types.period
    import capo_deadline.types.sessions_statistics_resources
    import capo_deadline.types.timestamp
    import capo_deadline.types.timezone
    import capo_deadline.types.usage_group_by
    import capo_deadline.types.usage_statistics


class StartSessionsStatisticsAggregationRequest(TypedDict, closed=True):
    farm_id: "capo_deadline.types.farm_id.FarmId"
    """The identifier of the farm that contains queues or fleets to return statistics for."""
    resource_ids: (
        "capo_deadline.types.sessions_statistics_resources.SessionsStatisticsResources"
    )
    """A list of fleet IDs or queue IDs to gather statistics for."""
    start_time: "capo_deadline.types.timestamp.Timestamp"
    """The Linux timestamp of the date and time that the statistics start."""
    end_time: "capo_deadline.types.timestamp.Timestamp"
    """The Linux timestamp of the date and time that the statistics end."""
    timezone: NotRequired["capo_deadline.types.timezone.Timezone"]
    """<p>The time zone to use for the statistics. Use UTC notation such as "UTC+8."</p>"""
    period: NotRequired["capo_deadline.types.period.Period"]
    """The period to aggregate the statistics."""
    group_by: "capo_deadline.types.usage_group_by.UsageGroupBy"
    """The field to use to group the statistics."""
    statistics: "capo_deadline.types.usage_statistics.UsageStatistics"
    """One to four statistics to return."""


# --- restJson1 ser/de ---
def _serialize_json(value: StartSessionsStatisticsAggregationRequest) -> dict:
    out: dict = {}
    import capo_deadline.types.sessions_statistics_resources

    out["resourceIds"] = (
        capo_deadline.types.sessions_statistics_resources._serialize_json(
            value["resource_ids"]
        )
    )
    import capo_deadline._protocol.serialize

    out["startTime"] = capo_deadline._protocol.serialize.fmt_date_time(
        value["start_time"]
    )
    import capo_deadline._protocol.serialize

    out["endTime"] = capo_deadline._protocol.serialize.fmt_date_time(value["end_time"])
    if "timezone" in value:
        out["timezone"] = value["timezone"]
    if "period" in value:
        import capo_deadline.types.period

        out["period"] = capo_deadline.types.period._serialize_json(value["period"])
    import capo_deadline.types.usage_group_by

    out["groupBy"] = capo_deadline.types.usage_group_by._serialize_json(
        value["group_by"]
    )
    import capo_deadline.types.usage_statistics

    out["statistics"] = capo_deadline.types.usage_statistics._serialize_json(
        value["statistics"]
    )
    return out
