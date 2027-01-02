"""Generated from Smithy shape ``com.amazonaws.datazone#StartNotebookImportOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.created_at
    import capo_datazone.types.created_by
    import capo_datazone.types.description
    import capo_datazone.types.domain_id
    import capo_datazone.types.notebook_id
    import capo_datazone.types.notebook_name
    import capo_datazone.types.notebook_status
    import capo_datazone.types.notebook_type
    import capo_datazone.types.project_id
    import capo_datazone.types.source_location


class StartNotebookImportOutput(TypedDict, closed=True):
    notebook_id: NotRequired["capo_datazone.types.notebook_id.NotebookId"]
    """<p>The identifier of the imported notebook.</p>"""
    status: NotRequired["capo_datazone.types.notebook_status.NotebookStatus"]
    """<p>The status of the notebook import.</p>"""
    domain_id: NotRequired["capo_datazone.types.domain_id.DomainId"]
    """<p>The identifier of the Amazon SageMaker Unified Studio domain.</p>"""
    owning_project_id: NotRequired["capo_datazone.types.project_id.ProjectId"]
    """<p>The identifier of the project that owns the imported notebook.</p>"""
    name: NotRequired["capo_datazone.types.notebook_name.NotebookName"]
    """<p>The name of the imported notebook.</p>"""
    description: NotRequired["capo_datazone.types.description.Description"]
    """<p>The description of the imported notebook.</p>"""
    type: NotRequired["capo_datazone.types.notebook_type.NotebookType"]
    """<p>The type of the imported notebook.</p>"""
    source_location: NotRequired["capo_datazone.types.source_location.SourceLocation"]
    """<p>The source location from which the notebook was imported.</p>"""
    created_at: NotRequired["capo_datazone.types.created_at.CreatedAt"]
    """<p>The timestamp of when the notebook import was started.</p>"""
    created_by: NotRequired["capo_datazone.types.created_by.CreatedBy"]
    """<p>The identifier of the user who started the notebook import.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartNotebookImportOutput:
    out: StartNotebookImportOutput = {}  # type: ignore[typeddict-item]
    if data.get("notebookId") is not None:
        out["notebook_id"] = data["notebookId"]
    if data.get("status") is not None:
        import capo_datazone.types.notebook_status

        out["status"] = capo_datazone.types.notebook_status._deserialize_json(
            data["status"]
        )
    if data.get("domainId") is not None:
        out["domain_id"] = data["domainId"]
    if data.get("owningProjectId") is not None:
        out["owning_project_id"] = data["owningProjectId"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("type") is not None:
        import capo_datazone.types.notebook_type

        out["type"] = capo_datazone.types.notebook_type._deserialize_json(data["type"])
    if data.get("sourceLocation") is not None:
        import capo_datazone.types.source_location

        out["source_location"] = capo_datazone.types.source_location._deserialize_json(
            data["sourceLocation"]
        )
    if data.get("createdAt") is not None:
        import capo_datazone.types.created_at

        out["created_at"] = capo_datazone.types.created_at._deserialize_json(
            data["createdAt"]
        )
    if data.get("createdBy") is not None:
        out["created_by"] = data["createdBy"]
    return out


def _redact_sensitive(value: StartNotebookImportOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "name" in value:
        out["name"] = "*** Sensitive Data Redacted ***"
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    if "source_location" in value:
        import capo_datazone.types.source_location

        out["source_location"] = capo_datazone.types.source_location._redact_sensitive(
            value["source_location"]
        )
    return out
