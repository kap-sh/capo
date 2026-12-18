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
def serialize_json(value: GetNotebookInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetNotebookInput:
    out: GetNotebookInput = {}  # type: ignore[typeddict-item]
    if data.get("domainIdentifier") is not None:
        out["domain_identifier"] = data["domainIdentifier"]
    else:
        out["domain_identifier"] = ""
    if data.get("identifier") is not None:
        out["identifier"] = data["identifier"]
    else:
        out["identifier"] = ""
    return out
