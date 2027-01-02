"""Generated from Smithy shape ``com.amazonaws.datazone#GetNotebookInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.domain_id
    import capo_datazone.types.notebook_id


class GetNotebookInput(TypedDict, closed=True):
    domain_identifier: "capo_datazone.types.domain_id.DomainId"
    """<p>The identifier of the Amazon SageMaker Unified Studio domain in which the notebook exists.</p>"""
    identifier: "capo_datazone.types.notebook_id.NotebookId"
    """<p>The identifier of the notebook.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetNotebookInput) -> dict:
    out: dict = {}
    return out
