"""Generated from Smithy shape ``com.amazonaws.athena#DeleteNotebookInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_athena.types.notebook_id


class DeleteNotebookInput(TypedDict, closed=True):
    notebook_id: "capo_athena.types.notebook_id.NotebookId"
    """<p>The ID of the notebook to delete.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteNotebookInput) -> dict:
    out: dict = {}
    return out
