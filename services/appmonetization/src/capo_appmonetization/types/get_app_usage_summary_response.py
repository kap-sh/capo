"""Generated from Smithy shape ``com.amazonaws.appmonetization#GetAppUsageSummaryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.timestamp
    import capo_appmonetization.types.usage_group_list
    import capo_appmonetization.types.usage_summary_dimension


class GetAppUsageSummaryResponse(TypedDict, closed=True):
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The ID of the app."""
    group_by: "capo_appmonetization.types.usage_summary_dimension.UsageSummaryDimension"
    """The dimension that the summary is grouped by."""
    total_events: "int"
    """The total number of usage events counted across the window."""
    groups: "capo_appmonetization.types.usage_group_list.UsageGroupList"
    """One row per value of the groupBy dimension (usage per metric, user, or UTC day)."""
    started_at: "capo_appmonetization.types.timestamp.Timestamp"
    """Start of the reporting window the summary covers."""
    ended_at: "capo_appmonetization.types.timestamp.Timestamp"
    """End of the reporting window the summary covers."""
    updated_at: "capo_appmonetization.types.timestamp.Timestamp"
    """The time the summary was last updated."""


# --- restJson1 ser/de ---
def serialize_json(value: GetAppUsageSummaryResponse) -> dict:
    out: dict = {}
    out["appId"] = value["app_id"]
    import capo_appmonetization.types.usage_summary_dimension

    out["groupBy"] = capo_appmonetization.types.usage_summary_dimension.serialize_json(
        value["group_by"]
    )
    out["totalEvents"] = value["total_events"]
    import capo_appmonetization.types.usage_group_list

    out["groups"] = capo_appmonetization.types.usage_group_list.serialize_json(
        value["groups"]
    )
    import capo_appmonetization.types.timestamp

    out["startedAt"] = capo_appmonetization.types.timestamp.serialize_json(
        value["started_at"]
    )
    import capo_appmonetization.types.timestamp

    out["endedAt"] = capo_appmonetization.types.timestamp.serialize_json(
        value["ended_at"]
    )
    import capo_appmonetization.types.timestamp

    out["updatedAt"] = capo_appmonetization.types.timestamp.serialize_json(
        value["updated_at"]
    )
    return out


def deserialize_json(data: dict) -> GetAppUsageSummaryResponse:
    out: GetAppUsageSummaryResponse = {}  # type: ignore[typeddict-item]
    if data.get("appId") is not None:
        out["app_id"] = data["appId"]
    else:
        out["app_id"] = ""
    if data.get("groupBy") is not None:
        import capo_appmonetization.types.usage_summary_dimension

        out["group_by"] = (
            capo_appmonetization.types.usage_summary_dimension.deserialize_json(
                data["groupBy"]
            )
        )
    else:
        import typing

        out["group_by"] = typing.cast(
            "capo_appmonetization.types.usage_summary_dimension.UsageSummaryDimension",
            "",
        )
    if data.get("totalEvents") is not None:
        out["total_events"] = data["totalEvents"]
    else:
        out["total_events"] = 0
    if data.get("groups") is not None:
        import capo_appmonetization.types.usage_group_list

        out["groups"] = capo_appmonetization.types.usage_group_list.deserialize_json(
            data["groups"]
        )
    else:
        out["groups"] = []
    if data.get("startedAt") is not None:
        import capo_appmonetization.types.timestamp

        out["started_at"] = capo_appmonetization.types.timestamp.deserialize_json(
            data["startedAt"]
        )
    else:
        import datetime

        out["started_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("endedAt") is not None:
        import capo_appmonetization.types.timestamp

        out["ended_at"] = capo_appmonetization.types.timestamp.deserialize_json(
            data["endedAt"]
        )
    else:
        import datetime

        out["ended_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("updatedAt") is not None:
        import capo_appmonetization.types.timestamp

        out["updated_at"] = capo_appmonetization.types.timestamp.deserialize_json(
            data["updatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out
