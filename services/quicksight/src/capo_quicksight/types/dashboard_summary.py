"""Generated from Smithy shape ``com.amazonaws.quicksight#DashboardSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.arn
    import capo_quicksight.types.dashboard_name
    import capo_quicksight.types.short_restrictive_resource_id
    import capo_quicksight.types.timestamp
    import capo_quicksight.types.version_number


class DashboardSummary(TypedDict, closed=True):
    arn: NotRequired["capo_quicksight.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the resource.</p>"""
    dashboard_id: NotRequired[
        "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
    ]
    """<p>Dashboard ID.</p>"""
    name: NotRequired["capo_quicksight.types.dashboard_name.DashboardName"]
    """<p>A display name for the dashboard.</p>"""
    created_time: NotRequired["capo_quicksight.types.timestamp.Timestamp"]
    """<p>The time that this dashboard was created.</p>"""
    last_updated_time: NotRequired["capo_quicksight.types.timestamp.Timestamp"]
    """<p>The last time that this dashboard was updated.</p>"""
    published_version_number: NotRequired[
        "capo_quicksight.types.version_number.VersionNumber"
    ]
    """<p>Published version number.</p>"""
    last_published_time: NotRequired["capo_quicksight.types.timestamp.Timestamp"]
    """<p>The last time that this dashboard was published.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DashboardSummary:
    out: DashboardSummary = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("DashboardId") is not None:
        out["dashboard_id"] = data["DashboardId"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("CreatedTime") is not None:
        import capo_quicksight.types.timestamp

        out["created_time"] = capo_quicksight.types.timestamp._deserialize_json(
            data["CreatedTime"]
        )
    if data.get("LastUpdatedTime") is not None:
        import capo_quicksight.types.timestamp

        out["last_updated_time"] = capo_quicksight.types.timestamp._deserialize_json(
            data["LastUpdatedTime"]
        )
    if data.get("PublishedVersionNumber") is not None:
        out["published_version_number"] = data["PublishedVersionNumber"]
    if data.get("LastPublishedTime") is not None:
        import capo_quicksight.types.timestamp

        out["last_published_time"] = capo_quicksight.types.timestamp._deserialize_json(
            data["LastPublishedTime"]
        )
    return out
