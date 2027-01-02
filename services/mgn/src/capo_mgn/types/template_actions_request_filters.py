"""Generated from Smithy shape ``com.amazonaws.mgn#TemplateActionsRequestFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.action_i_ds


class TemplateActionsRequestFilters(TypedDict, closed=True):
    action_i_ds: NotRequired["capo_mgn.types.action_i_ds.ActionIDs"]
    """<p>Action IDs to filter template post migration custom actions by.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TemplateActionsRequestFilters) -> dict:
    out: dict = {}
    if "action_i_ds" in value:
        import capo_mgn.types.action_i_ds

        out["actionIDs"] = capo_mgn.types.action_i_ds._serialize_json(
            value["action_i_ds"]
        )
    return out
