"""Generated from Smithy shape ``com.amazonaws.quicksight#AmazonQInQuickSightDashboardConfigurations``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.executive_summary_configurations


class AmazonQInQuickSightDashboardConfigurations(TypedDict, closed=True):
    executive_summary: NotRequired[
        "capo_quicksight.types.executive_summary_configurations.ExecutiveSummaryConfigurations"
    ]
    """<p>A generated executive summary of an embedded Quick Sight dashboard.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AmazonQInQuickSightDashboardConfigurations) -> dict:
    out: dict = {}
    if "executive_summary" in value:
        import capo_quicksight.types.executive_summary_configurations

        out["ExecutiveSummary"] = (
            capo_quicksight.types.executive_summary_configurations._serialize_json(
                value["executive_summary"]
            )
        )
    return out
