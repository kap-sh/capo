"""Generated from Smithy shape ``com.amazonaws.athena#GetNotebookMetadataInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_athena.types.notebook_id


class GetNotebookMetadataInput(TypedDict, closed=True):
    notebook_id: "capo_athena.types.notebook_id.NotebookId"
    """<p>The ID of the notebook whose metadata is to be retrieved.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetNotebookMetadataInput) -> dict:
    out: dict = {}
    return out
