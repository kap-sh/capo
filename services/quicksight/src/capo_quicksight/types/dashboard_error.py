"""Generated from Smithy shape ``com.amazonaws.quicksight#DashboardError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.dashboard_error_type
    import capo_quicksight.types.entity_list
    import capo_quicksight.types.non_empty_string


class DashboardError(TypedDict, closed=True):
    type: NotRequired["capo_quicksight.types.dashboard_error_type.DashboardErrorType"]
    """<p>Type.</p>"""
    message: NotRequired["capo_quicksight.types.non_empty_string.NonEmptyString"]
    """<p>Message.</p>"""
    violated_entities: NotRequired["capo_quicksight.types.entity_list.EntityList"]
    """<p>Lists the violated entities that caused the dashboard error.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DashboardError:
    out: DashboardError = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_quicksight.types.dashboard_error_type

        out["type"] = capo_quicksight.types.dashboard_error_type._deserialize_json(
            data["Type"]
        )
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    if data.get("ViolatedEntities") is not None:
        import capo_quicksight.types.entity_list

        out["violated_entities"] = capo_quicksight.types.entity_list._deserialize_json(
            data["ViolatedEntities"]
        )
    return out
