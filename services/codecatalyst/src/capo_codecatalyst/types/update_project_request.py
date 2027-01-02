"""Generated from Smithy shape ``com.amazonaws.codecatalyst#UpdateProjectRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecatalyst.types.name_string
    import capo_codecatalyst.types.project_description


class UpdateProjectRequest(TypedDict, closed=True):
    space_name: "capo_codecatalyst.types.name_string.NameString"
    """<p>The name of the space.</p>"""
    name: "capo_codecatalyst.types.name_string.NameString"
    """<p>The name of the project.</p>"""
    description: NotRequired[
        "capo_codecatalyst.types.project_description.ProjectDescription"
    ]
    """<p>The description of the project.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateProjectRequest) -> dict:
    out: dict = {}
    if "description" in value:
        out["description"] = value["description"]
    return out
