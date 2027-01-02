"""Generated from Smithy shape ``com.amazonaws.athena#GetNotebookMetadataOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.notebook_metadata


class GetNotebookMetadataOutput(TypedDict, closed=True):
    notebook_metadata: NotRequired[
        "capo_athena.types.notebook_metadata.NotebookMetadata"
    ]
    """<p>The metadata that is returned for the specified notebook ID.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetNotebookMetadataOutput:
    out: GetNotebookMetadataOutput = {}  # type: ignore[typeddict-item]
    if data.get("NotebookMetadata") is not None:
        import capo_athena.types.notebook_metadata

        out["notebook_metadata"] = (
            capo_athena.types.notebook_metadata._deserialize_json(
                data["NotebookMetadata"]
            )
        )
    return out
