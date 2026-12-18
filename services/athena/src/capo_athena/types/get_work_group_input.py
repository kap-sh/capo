"""Generated from Smithy shape ``com.amazonaws.athena#GetWorkGroupInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_athena.types.work_group_name


class GetWorkGroupInput(TypedDict, closed=True):
    work_group: "capo_athena.types.work_group_name.WorkGroupName"
    """<p>The name of the workgroup.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetWorkGroupInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetWorkGroupInput:
    out: GetWorkGroupInput = {}  # type: ignore[typeddict-item]
    if data.get("WorkGroup") is not None:
        out["work_group"] = data["WorkGroup"]
    else:
        out["work_group"] = ""
    return out
