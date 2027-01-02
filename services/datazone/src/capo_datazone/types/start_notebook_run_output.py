"""Generated from Smithy shape ``com.amazonaws.datazone#StartNotebookRunOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_datazone.types.cell_order
    import capo_datazone.types.compute_config
    import capo_datazone.types.created_at
    import capo_datazone.types.created_by
    import capo_datazone.types.domain_id
    import capo_datazone.types.environment_config
    import capo_datazone.types.metadata
    import capo_datazone.types.network_config
    import capo_datazone.types.notebook_id
    import capo_datazone.types.notebook_run_error
    import capo_datazone.types.notebook_run_id
    import capo_datazone.types.notebook_run_status
    import capo_datazone.types.notification_config
    import capo_datazone.types.parameters
    import capo_datazone.types.project_id
    import capo_datazone.types.schedule_id
    import capo_datazone.types.storage_config
    import capo_datazone.types.timeout_config
    import capo_datazone.types.trigger_source
    import capo_datazone.types.updated_at
    import capo_datazone.types.updated_by


class StartNotebookRunOutput(TypedDict, closed=True):
    id: "capo_datazone.types.notebook_run_id.NotebookRunId"
    """<p>The identifier of the notebook run.</p>"""
    domain_id: "capo_datazone.types.domain_id.DomainId"
    """<p>The identifier of the Amazon SageMaker Unified Studio domain.</p>"""
    owning_project_id: "capo_datazone.types.project_id.ProjectId"
    """<p>The identifier of the project that owns the notebook run.</p>"""
    notebook_id: "capo_datazone.types.notebook_id.NotebookId"
    """<p>The identifier of the notebook.</p>"""
    schedule_id: NotRequired["capo_datazone.types.schedule_id.ScheduleId"]
    """<p>The identifier of the schedule associated with the notebook run.</p>"""
    status: "capo_datazone.types.notebook_run_status.NotebookRunStatus"
    """<p>The status of the notebook run.</p>"""
    cell_order: NotRequired["capo_datazone.types.cell_order.CellOrder"]
    """<p>The ordered list of cells in the notebook run.</p>"""
    metadata: NotRequired["capo_datazone.types.metadata.Metadata"]
    """<p>The metadata of the notebook run.</p>"""
    parameters: NotRequired["capo_datazone.types.parameters.Parameters"]
    """<p>The sensitive parameters of the notebook run.</p>"""
    compute_configuration: NotRequired[
        "capo_datazone.types.compute_config.ComputeConfig"
    ]
    """<p>The compute configuration of the notebook run.</p>"""
    network_configuration: NotRequired[
        "capo_datazone.types.network_config.NetworkConfig"
    ]
    """<p>The network configuration of the notebook run.</p>"""
    timeout_configuration: NotRequired[
        "capo_datazone.types.timeout_config.TimeoutConfig"
    ]
    """<p>The timeout configuration of the notebook run.</p>"""
    environment_configuration: NotRequired[
        "capo_datazone.types.environment_config.EnvironmentConfig"
    ]
    """<p>The environment configuration of the notebook run, including image version and package settings.</p>"""
    storage_configuration: NotRequired[
        "capo_datazone.types.storage_config.StorageConfig"
    ]
    """<p>The storage configuration of the notebook run, including the Amazon Simple Storage Service path and KMS key ARN.</p>"""
    notification_configuration: NotRequired[
        "capo_datazone.types.notification_config.NotificationConfig"
    ]
    """<p>The notification configuration of the notebook run, including the notebook run states that trigger notifications.</p>"""
    trigger_source: NotRequired["capo_datazone.types.trigger_source.TriggerSource"]
    """<p>The source that triggered the notebook run.</p>"""
    error: NotRequired["capo_datazone.types.notebook_run_error.NotebookRunError"]
    """<p>The error details if the notebook run failed.</p>"""
    created_at: NotRequired["capo_datazone.types.created_at.CreatedAt"]
    """<p>The timestamp of when the notebook run was created.</p>"""
    created_by: NotRequired["capo_datazone.types.created_by.CreatedBy"]
    """<p>The identifier of the user who created the notebook run.</p>"""
    updated_at: NotRequired["capo_datazone.types.updated_at.UpdatedAt"]
    """<p>The timestamp of when the notebook run was last updated.</p>"""
    updated_by: NotRequired["capo_datazone.types.updated_by.UpdatedBy"]
    """<p>The identifier of the user who last updated the notebook run.</p>"""
    started_at: NotRequired["datetime.datetime"]
    """<p>The timestamp of when the notebook run started executing.</p>"""
    completed_at: NotRequired["datetime.datetime"]
    """<p>The timestamp of when the notebook run completed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartNotebookRunOutput:
    out: StartNotebookRunOutput = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("domainId") is not None:
        out["domain_id"] = data["domainId"]
    else:
        out["domain_id"] = ""
    if data.get("owningProjectId") is not None:
        out["owning_project_id"] = data["owningProjectId"]
    else:
        out["owning_project_id"] = ""
    if data.get("notebookId") is not None:
        out["notebook_id"] = data["notebookId"]
    else:
        out["notebook_id"] = ""
    if data.get("scheduleId") is not None:
        out["schedule_id"] = data["scheduleId"]
    if data.get("status") is not None:
        import capo_datazone.types.notebook_run_status

        out["status"] = capo_datazone.types.notebook_run_status._deserialize_json(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_datazone.types.notebook_run_status.NotebookRunStatus", ""
        )
    if data.get("cellOrder") is not None:
        import capo_datazone.types.cell_order

        out["cell_order"] = capo_datazone.types.cell_order._deserialize_json(
            data["cellOrder"]
        )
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
    if data.get("computeConfiguration") is not None:
        import capo_datazone.types.compute_config

        out["compute_configuration"] = (
            capo_datazone.types.compute_config._deserialize_json(
                data["computeConfiguration"]
            )
        )
    if data.get("networkConfiguration") is not None:
        import capo_datazone.types.network_config

        out["network_configuration"] = (
            capo_datazone.types.network_config._deserialize_json(
                data["networkConfiguration"]
            )
        )
    if data.get("timeoutConfiguration") is not None:
        import capo_datazone.types.timeout_config

        out["timeout_configuration"] = (
            capo_datazone.types.timeout_config._deserialize_json(
                data["timeoutConfiguration"]
            )
        )
    if data.get("environmentConfiguration") is not None:
        import capo_datazone.types.environment_config

        out["environment_configuration"] = (
            capo_datazone.types.environment_config._deserialize_json(
                data["environmentConfiguration"]
            )
        )
    if data.get("storageConfiguration") is not None:
        import capo_datazone.types.storage_config

        out["storage_configuration"] = (
            capo_datazone.types.storage_config._deserialize_json(
                data["storageConfiguration"]
            )
        )
    if data.get("notificationConfiguration") is not None:
        import capo_datazone.types.notification_config

        out["notification_configuration"] = (
            capo_datazone.types.notification_config._deserialize_json(
                data["notificationConfiguration"]
            )
        )
    if data.get("triggerSource") is not None:
        import capo_datazone.types.trigger_source

        out["trigger_source"] = capo_datazone.types.trigger_source._deserialize_json(
            data["triggerSource"]
        )
    if data.get("error") is not None:
        import capo_datazone.types.notebook_run_error

        out["error"] = capo_datazone.types.notebook_run_error._deserialize_json(
            data["error"]
        )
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
    if data.get("startedAt") is not None:
        import capo_datazone.types._prelude.timestamp

        out["started_at"] = capo_datazone.types._prelude.timestamp._deserialize_json(
            data["startedAt"]
        )
    if data.get("completedAt") is not None:
        import capo_datazone.types._prelude.timestamp

        out["completed_at"] = capo_datazone.types._prelude.timestamp._deserialize_json(
            data["completedAt"]
        )
    return out


def _redact_sensitive(value: StartNotebookRunOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "metadata" in value:
        import capo_datazone.types.metadata

        out["metadata"] = capo_datazone.types.metadata._redact_sensitive(
            value["metadata"]
        )
    if "parameters" in value:
        out["parameters"] = "*** Sensitive Data Redacted ***"
    return out
