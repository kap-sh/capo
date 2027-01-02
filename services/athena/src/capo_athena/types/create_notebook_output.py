"""Generated from Smithy shape ``com.amazonaws.athena#CreateNotebookOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.notebook_id


class CreateNotebookOutput(TypedDict, closed=True):
    notebook_id: NotRequired["capo_athena.types.notebook_id.NotebookId"]
    """<p>A unique identifier for the notebook.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateNotebookOutput:
    out: CreateNotebookOutput = {}  # type: ignore[typeddict-item]
    if data.get("NotebookId") is not None:
        out["notebook_id"] = data["NotebookId"]
    return out
