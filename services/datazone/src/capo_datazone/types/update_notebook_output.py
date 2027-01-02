"""Generated from Smithy shape ``com.amazonaws.datazone#UpdateNotebookOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_datazone.types.cell_order
    import capo_datazone.types.compute_id
    import capo_datazone.types.created_at
    import capo_datazone.types.created_by
    import capo_datazone.types.description
    import capo_datazone.types.domain_id
    import capo_datazone.types.environment_config
    import capo_datazone.types.git_metadata
    import capo_datazone.types.metadata
    import capo_datazone.types.notebook_error
    import capo_datazone.types.notebook_id
    import capo_datazone.types.notebook_name
    import capo_datazone.types.notebook_status
    import capo_datazone.types.notebook_type
    import capo_datazone.types.parameters
    import capo_datazone.types.project_id
    import capo_datazone.types.updated_at
    import capo_datazone.types.updated_by


class UpdateNotebookOutput(TypedDict, closed=True):
    id: "capo_datazone.types.notebook_id.NotebookId"
    """<p>The identifier of the notebook.</p>"""
    name: "capo_datazone.types.notebook_name.NotebookName"
    """<p>The name of the notebook.</p>"""
    owning_project_id: "capo_datazone.types.project_id.ProjectId"
    """<p>The identifier of the project that owns the notebook.</p>"""
    domain_id: "capo_datazone.types.domain_id.DomainId"
    """<p>The identifier of the Amazon SageMaker Unified Studio domain.</p>"""
    cell_order: "capo_datazone.types.cell_order.CellOrder"
    """<p>The ordered list of cells in the notebook.</p>"""
    status: "capo_datazone.types.notebook_status.NotebookStatus"
    """<p>The status of the notebook.</p>"""
    type: NotRequired["capo_datazone.types.notebook_type.NotebookType"]
    """<p>The type of the notebook.</p>"""
    description: NotRequired["capo_datazone.types.description.Description"]
    """<p>The description of the notebook.</p>"""
    created_at: NotRequired["capo_datazone.types.created_at.CreatedAt"]
    """<p>The timestamp of when the notebook was created.</p>"""
    created_by: NotRequired["capo_datazone.types.created_by.CreatedBy"]
    """<p>The identifier of the user who created the notebook.</p>"""
    updated_at: NotRequired["capo_datazone.types.updated_at.UpdatedAt"]
    """<p>The timestamp of when the notebook was last updated.</p>"""
    updated_by: NotRequired["capo_datazone.types.updated_by.UpdatedBy"]
    """<p>The identifier of the user who last updated the notebook.</p>"""
    locked_by: NotRequired["str"]
    """<p>The identifier of the user who locked the notebook.</p>"""
    locked_at: NotRequired["datetime.datetime"]
    """<p>The timestamp of when the notebook was locked.</p>"""
    lock_expires_at: NotRequired["datetime.datetime"]
    """<p>The timestamp of when the notebook lock expires.</p>"""
    compute_id: NotRequired["capo_datazone.types.compute_id.ComputeId"]
    """<p>The identifier of the compute associated with the notebook.</p>"""
    metadata: NotRequired["capo_datazone.types.metadata.Metadata"]
    """<p>The metadata of the notebook.</p>"""
    parameters: NotRequired["capo_datazone.types.parameters.Parameters"]
    """<p>The sensitive parameters of the notebook.</p>"""
    environment_configuration: NotRequired[
        "capo_datazone.types.environment_config.EnvironmentConfig"
    ]
    """<p>The environment configuration of the notebook.</p>"""
    error: NotRequired["capo_datazone.types.notebook_error.NotebookError"]
    """<p>The error details if the notebook is in a failed state.</p>"""
    git_metadata: NotRequired["capo_datazone.types.git_metadata.GitMetadata"]
    """<p>The Git metadata associated with the notebook.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateNotebookOutput:
    out: UpdateNotebookOutput = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("owningProjectId") is not None:
        out["owning_project_id"] = data["owningProjectId"]
    else:
        out["owning_project_id"] = ""
    if data.get("domainId") is not None:
        out["domain_id"] = data["domainId"]
    else:
        out["domain_id"] = ""
    if data.get("cellOrder") is not None:
        import capo_datazone.types.cell_order

        out["cell_order"] = capo_datazone.types.cell_order._deserialize_json(
            data["cellOrder"]
        )
    else:
        out["cell_order"] = []
    if data.get("status") is not None:
        import capo_datazone.types.notebook_status

        out["status"] = capo_datazone.types.notebook_status._deserialize_json(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_datazone.types.notebook_status.NotebookStatus", ""
        )
    if data.get("type") is not None:
        import capo_datazone.types.notebook_type

        out["type"] = capo_datazone.types.notebook_type._deserialize_json(data["type"])
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("createdAt") is not None:
        import capo_datazone.types.created_at

        out["created_at"] = capo_datazone.types.created_at._deserialize_json(
            data["createdAt"]
        )
    if data.get("createdBy") is not None:
        out["created_by"] = data["createdBy"]
    if data.get("updatedAt") is not None:
        import capo_datazone.types.updated_at

        out["updated_at"] = capo_datazone.types.updated_at._deserialize_json(
            data["updatedAt"]
        )
    if data.get("updatedBy") is not None:
        out["updated_by"] = data["updatedBy"]
    if data.get("lockedBy") is not None:
        out["locked_by"] = data["lockedBy"]
    if data.get("lockedAt") is not None:
        import capo_datazone.types._prelude.timestamp

        out["locked_at"] = capo_datazone.types._prelude.timestamp._deserialize_json(
            data["lockedAt"]
        )
    if data.get("lockExpiresAt") is not None:
        import capo_datazone.types._prelude.timestamp

        out["lock_expires_at"] = (
            capo_datazone.types._prelude.timestamp._deserialize_json(
                data["lockExpiresAt"]
            )
        )
    if data.get("computeId") is not None:
        out["compute_id"] = data["computeId"]
    if data.get("metadata") is not None:
        import capo_datazone.types.metadata

        out["metadata"] = capo_datazone.types.metadata._deserialize_json(
            data["metadata"]
        )
    if data.get("parameters") is not None:
        import capo_datazone.types.parameters

        out["parameters"] = capo_datazone.types.parameters._deserialize_json(
            data["parameters"]
        )
    if data.get("environmentConfiguration") is not None:
        import capo_datazone.types.environment_config

        out["environment_configuration"] = (
            capo_datazone.types.environment_config._deserialize_json(
                data["environmentConfiguration"]
            )
        )
    if data.get("error") is not None:
        import capo_datazone.types.notebook_error

        out["error"] = capo_datazone.types.notebook_error._deserialize_json(
            data["error"]
        )
    if data.get("gitMetadata") is not None:
        import capo_datazone.types.git_metadata

        out["git_metadata"] = capo_datazone.types.git_metadata._deserialize_json(
            data["gitMetadata"]
        )
    return out


def _redact_sensitive(value: UpdateNotebookOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "name" in value:
        out["name"] = "*** Sensitive Data Redacted ***"
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    if "metadata" in value:
        import capo_datazone.types.metadata

        out["metadata"] = capo_datazone.types.metadata._redact_sensitive(
            value["metadata"]
        )
    if "parameters" in value:
        out["parameters"] = "*** Sensitive Data Redacted ***"
    if "git_metadata" in value:
        import capo_datazone.types.git_metadata

        out["git_metadata"] = capo_datazone.types.git_metadata._redact_sensitive(
            value["git_metadata"]
        )
    return out
