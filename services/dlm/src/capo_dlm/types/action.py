"""Generated from Smithy shape ``com.amazonaws.dlm#Action``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dlm.types.action_name
    import capo_dlm.types.cross_region_copy_action_list


class Action(TypedDict, closed=True):
    name: NotRequired["capo_dlm.types.action_name.ActionName"]
    """<p>A descriptive name for the action.</p>"""
    cross_region_copy: NotRequired[
        "capo_dlm.types.cross_region_copy_action_list.CrossRegionCopyActionList"
    ]
    """<p>The rule for copying shared snapshots across Regions.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Action) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "cross_region_copy" in value:
        import capo_dlm.types.cross_region_copy_action_list

        out["CrossRegionCopy"] = (
            capo_dlm.types.cross_region_copy_action_list._serialize_json(
                value["cross_region_copy"]
            )
        )
    return out


def _deserialize_json(data: dict) -> Action:
    out: Action = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("CrossRegionCopy") is not None:
        import capo_dlm.types.cross_region_copy_action_list

        out["cross_region_copy"] = (
            capo_dlm.types.cross_region_copy_action_list._deserialize_json(
                data["CrossRegionCopy"]
            )
        )
    return out
