"""Generated from Smithy shape ``com.amazonaws.athena#ExportNotebookOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.notebook_metadata
    import capo_athena.types.payload


class ExportNotebookOutput(TypedDict, closed=True):
    notebook_metadata: NotRequired[
        "capo_athena.types.notebook_metadata.NotebookMetadata"
    ]
    """<p>The notebook metadata, including notebook ID, notebook name, and workgroup name.</p>"""
    payload: NotRequired["capo_athena.types.payload.Payload"]
    """<p>The content of the exported notebook.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExportNotebookOutput:
    out: ExportNotebookOutput = {}  # type: ignore[typeddict-item]
    if data.get("NotebookMetadata") is not None:
        import capo_athena.types.notebook_metadata

        out["notebook_metadata"] = (
            capo_athena.types.notebook_metadata._deserialize_json(
                data["NotebookMetadata"]
            )
        )
    if data.get("Payload") is not None:
        out["payload"] = data["Payload"]
    return out
