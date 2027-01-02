"""Generated from Smithy shape ``com.amazonaws.athena#CapacityAssignment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.work_group_names_list


class CapacityAssignment(TypedDict, closed=True):
    work_group_names: NotRequired[
        "capo_athena.types.work_group_names_list.WorkGroupNamesList"
    ]
    """<p>The list of workgroup names for the capacity assignment.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CapacityAssignment) -> dict:
    out: dict = {}
    if "work_group_names" in value:
        import capo_athena.types.work_group_names_list

        out["WorkGroupNames"] = capo_athena.types.work_group_names_list._serialize_json(
            value["work_group_names"]
        )
    return out


def _deserialize_json(data: dict) -> CapacityAssignment:
    out: CapacityAssignment = {}  # type: ignore[typeddict-item]
    if data.get("WorkGroupNames") is not None:
        import capo_athena.types.work_group_names_list

        out["work_group_names"] = (
            capo_athena.types.work_group_names_list._deserialize_json(
                data["WorkGroupNames"]
            )
        )
    return out
