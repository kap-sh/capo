"""Generated from Smithy shape ``com.amazonaws.quicksight#AnonymousUserDashboardVisualEmbeddingConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.dashboard_visual_id


class AnonymousUserDashboardVisualEmbeddingConfiguration(TypedDict, closed=True):
    initial_dashboard_visual_id: (
        "capo_quicksight.types.dashboard_visual_id.DashboardVisualId"
    )
    """<p>The visual ID for the visual that you want the user to see. This ID is included in the output URL. When the URL in response is accessed, Amazon Quick Sight renders this visual.</p> <p>The Amazon Resource Name (ARN) of the dashboard that the visual belongs to must be included in the <code>AuthorizedResourceArns</code> parameter. Otherwise, the request will fail with <code>InvalidParameterValueException</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AnonymousUserDashboardVisualEmbeddingConfiguration) -> dict:
    out: dict = {}
    import capo_quicksight.types.dashboard_visual_id

    out["InitialDashboardVisualId"] = (
        capo_quicksight.types.dashboard_visual_id._serialize_json(
            value["initial_dashboard_visual_id"]
        )
    )
    return out
