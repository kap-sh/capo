"""Generated from Smithy shape ``com.amazonaws.quicksight#DashboardVisualResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.dashboard_name
    import capo_quicksight.types.qa_url
    import capo_quicksight.types.sheet_name
    import capo_quicksight.types.short_restrictive_resource_id
    import capo_quicksight.types.visual_subtitle
    import capo_quicksight.types.visual_title


class DashboardVisualResult(TypedDict, closed=True):
    dashboard_id: NotRequired[
        "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
    ]
    """<p>The ID of the dashboard.</p>"""
    dashboard_name: NotRequired["capo_quicksight.types.dashboard_name.DashboardName"]
    """<p>The name of the dashboard.</p>"""
    sheet_id: NotRequired[
        "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
    ]
    """<p>The ID of the sheet.</p>"""
    sheet_name: NotRequired["capo_quicksight.types.sheet_name.SheetName"]
    """<p>The name of the sheet.</p>"""
    visual_id: NotRequired[
        "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
    ]
    """<p>The ID of the visual.</p>"""
    visual_title: NotRequired["capo_quicksight.types.visual_title.VisualTitle"]
    """<p>The title of the visual.</p>"""
    visual_subtitle: NotRequired["capo_quicksight.types.visual_subtitle.VisualSubtitle"]
    """<p>The subtitle of the visual.</p>"""
    dashboard_url: NotRequired["capo_quicksight.types.qa_url.QAUrl"]
    """<p>The URL of the dashboard.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DashboardVisualResult:
    out: DashboardVisualResult = {}  # type: ignore[typeddict-item]
    if data.get("DashboardId") is not None:
        out["dashboard_id"] = data["DashboardId"]
    if data.get("DashboardName") is not None:
        out["dashboard_name"] = data["DashboardName"]
    if data.get("SheetId") is not None:
        out["sheet_id"] = data["SheetId"]
    if data.get("SheetName") is not None:
        out["sheet_name"] = data["SheetName"]
    if data.get("VisualId") is not None:
        out["visual_id"] = data["VisualId"]
    if data.get("VisualTitle") is not None:
        out["visual_title"] = data["VisualTitle"]
    if data.get("VisualSubtitle") is not None:
        out["visual_subtitle"] = data["VisualSubtitle"]
    if data.get("DashboardUrl") is not None:
        out["dashboard_url"] = data["DashboardUrl"]
    return out
