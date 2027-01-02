"""Generated from Smithy shape ``com.amazonaws.quicksight#AppSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.app_id
    import capo_quicksight.types.app_name
    import capo_quicksight.types.app_visibility
    import capo_quicksight.types.timestamp


class AppSummary(TypedDict, closed=True):
    app_id: NotRequired["capo_quicksight.types.app_id.AppId"]
    """<p>The ID of the app.</p>"""
    arn: NotRequired["str"]
    """<p>The Amazon Resource Name (ARN) of the app.</p>"""
    name: NotRequired["capo_quicksight.types.app_name.AppName"]
    """<p>The display name of the app.</p>"""
    created_time: NotRequired["capo_quicksight.types.timestamp.Timestamp"]
    """<p>The time that the app was created.</p>"""
    last_updated_time: NotRequired["capo_quicksight.types.timestamp.Timestamp"]
    """<p>The time that the app was last updated.</p>"""
    visibility: NotRequired["capo_quicksight.types.app_visibility.AppVisibility"]
    """<p>The sharing status of the app: <code>PUBLIC</code> if the app is shared publicly, or <code>PRIVATE</code> if it is private.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AppSummary:
    out: AppSummary = {}  # type: ignore[typeddict-item]
    if data.get("AppId") is not None:
        out["app_id"] = data["AppId"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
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
    if data.get("Visibility") is not None:
        import capo_quicksight.types.app_visibility

        out["visibility"] = capo_quicksight.types.app_visibility._deserialize_json(
            data["Visibility"]
        )
    return out
