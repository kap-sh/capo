"""Generated from Smithy shape ``com.amazonaws.databrew#DeleteProjectRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_databrew.types.project_name


class DeleteProjectRequest(TypedDict, closed=True):
    name: "capo_databrew.types.project_name.ProjectName"
    """<p>The name of the project to be deleted.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteProjectRequest) -> dict:
    out: dict = {}
    return out
