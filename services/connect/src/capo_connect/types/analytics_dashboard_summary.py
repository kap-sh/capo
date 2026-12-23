"""Generated from Smithy shape ``com.amazonaws.connect#AnalyticsDashboardSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.analytics_dashboard_id
    import capo_connect.types.analytics_dashboard_name
    import capo_connect.types.analytics_dashboard_status
    import capo_connect.types.analytics_dashboard_type
    import capo_connect.types.arn
    import capo_connect.types.region_name
    import capo_connect.types.timestamp


class AnalyticsDashboardSummary(TypedDict, closed=True):
    arn: "capo_connect.types.arn.ARN"
    """<p>The Amazon Resource Name (ARN) of the dashboard.</p>"""
    id: "capo_connect.types.analytics_dashboard_id.AnalyticsDashboardId"
    """<p>The identifier of the dashboard.</p>"""
    name: "capo_connect.types.analytics_dashboard_name.AnalyticsDashboardName"
    """<p>The name of the dashboard.</p>"""
    status: "capo_connect.types.analytics_dashboard_status.AnalyticsDashboardStatus"
    """<p>The status of the dashboard.</p>"""
    type: "capo_connect.types.analytics_dashboard_type.AnalyticsDashboardType"
    """<p>The type of the dashboard.</p>"""
    last_modified_region: NotRequired["capo_connect.types.region_name.RegionName"]
    """<p>The Region where the dashboard was last modified.</p>"""
    last_modified_time: NotRequired["capo_connect.types.timestamp.Timestamp"]
    """<p>The timestamp of when the dashboard was last modified.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: AnalyticsDashboardSummary) -> dict:
    out: dict = {}
    out["Arn"] = value["arn"]
    out["Id"] = value["id"]
    out["Name"] = value["name"]
    import capo_connect.types.analytics_dashboard_status

    out["Status"] = capo_connect.types.analytics_dashboard_status.serialize_json(
        value["status"]
    )
    import capo_connect.types.analytics_dashboard_type

    out["Type"] = capo_connect.types.analytics_dashboard_type.serialize_json(
        value["type"]
    )
    if "last_modified_region" in value:
        out["LastModifiedRegion"] = value["last_modified_region"]
    if "last_modified_time" in value:
        import capo_connect.types.timestamp

        out["LastModifiedTime"] = capo_connect.types.timestamp.serialize_json(
            value["last_modified_time"]
        )
    return out


def deserialize_json(data: dict) -> AnalyticsDashboardSummary:
    out: AnalyticsDashboardSummary = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    else:
        out["arn"] = ""
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    else:
        out["id"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("Status") is not None:
        import capo_connect.types.analytics_dashboard_status

        out["status"] = capo_connect.types.analytics_dashboard_status.deserialize_json(
            data["Status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_connect.types.analytics_dashboard_status.AnalyticsDashboardStatus", ""
        )
    if data.get("Type") is not None:
        import capo_connect.types.analytics_dashboard_type

        out["type"] = capo_connect.types.analytics_dashboard_type.deserialize_json(
            data["Type"]
        )
    else:
        import typing

        out["type"] = typing.cast(
            "capo_connect.types.analytics_dashboard_type.AnalyticsDashboardType", ""
        )
    if data.get("LastModifiedRegion") is not None:
        out["last_modified_region"] = data["LastModifiedRegion"]
    if data.get("LastModifiedTime") is not None:
        import capo_connect.types.timestamp

        out["last_modified_time"] = capo_connect.types.timestamp.deserialize_json(
            data["LastModifiedTime"]
        )
    return out
