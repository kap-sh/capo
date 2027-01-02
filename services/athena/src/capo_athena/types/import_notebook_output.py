"""Generated from Smithy shape ``com.amazonaws.athena#ImportNotebookOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.notebook_id


class ImportNotebookOutput(TypedDict, closed=True):
    notebook_id: NotRequired["capo_athena.types.notebook_id.NotebookId"]
    """<p>The ID assigned to the imported notebook.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ImportNotebookOutput:
    out: ImportNotebookOutput = {}  # type: ignore[typeddict-item]
    if data.get("NotebookId") is not None:
        out["notebook_id"] = data["NotebookId"]
    return out
