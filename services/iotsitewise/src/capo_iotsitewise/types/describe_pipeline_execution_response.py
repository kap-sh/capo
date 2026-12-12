"""Generated from Smithy shape ``com.amazonaws.iotsitewise#DescribePipelineExecutionResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_iotsitewise.errors import DeserializationError

if TYPE_CHECKING:
    import datetime

    import capo_iotsitewise.types.artifacts_persistence_configuration
    import capo_iotsitewise.types.artifacts_persistence_status
    import capo_iotsitewise.types.compute_node_execution_details_list
    import capo_iotsitewise.types.execution_environment_variables
    import capo_iotsitewise.types.execution_priority
    import capo_iotsitewise.types.id
    import capo_iotsitewise.types.mount_overrides
    import capo_iotsitewise.types.pagination_token
    import capo_iotsitewise.types.pipeline_execution_status
    import capo_iotsitewise.types.resource_name
    import capo_iotsitewise.types.version
    import capo_iotsitewise.types.workspace_name


class DescribePipelineExecutionResponse(TypedDict, closed=True):
    pipeline_execution_id: "capo_iotsitewise.types.id.ID"
    """<p>The unique identifier of the pipeline execution.</p>"""
    pipeline_name: "capo_iotsitewise.types.resource_name.ResourceName"
    """<p>The name of the pipeline.</p>"""
    workspace_name: "capo_iotsitewise.types.workspace_name.WorkspaceName"
    """<p>The name of the workspace.</p>"""
    pipeline_version: "capo_iotsitewise.types.version.Version"
    """<p>The pipeline version this execution ran against.</p>"""
    status: "capo_iotsitewise.types.pipeline_execution_status.PipelineExecutionStatus"
    """<p>The current execution status of the pipeline.</p>"""
    start_time: NotRequired["datetime.datetime"]
    """<p>The time the pipeline execution started, in Unix epoch time.</p>"""
    end_time: NotRequired["datetime.datetime"]
    """<p>The time the pipeline execution completed, in Unix epoch time.</p>"""
    request_environment_variables: "capo_iotsitewise.types.execution_environment_variables.ExecutionEnvironmentVariables"
    """<p>The environment variables provided as input for the pipeline execution.</p>"""
    request_mount_overrides: NotRequired[
        "capo_iotsitewise.types.mount_overrides.MountOverrides"
    ]
    """<p>The mount overrides provided as input for the pipeline execution. Present when mount overrides were supplied at execution time.</p>"""
    execution_priority: NotRequired[
        "capo_iotsitewise.types.execution_priority.ExecutionPriority"
    ]
    """<p>Scheduling priority for the execution. When not specified, defaults to lowest priority.</p>"""
    artifacts_persistence_configuration: NotRequired[
        "capo_iotsitewise.types.artifacts_persistence_configuration.ArtifactsPersistenceConfiguration"
    ]
    """<p>The effective artifacts persistence configuration captured when this execution was started. This value is unaffected by subsequent updates to the pipeline.</p>"""
    artifacts_persistence_status: NotRequired[
        "capo_iotsitewise.types.artifacts_persistence_status.ArtifactsPersistenceStatus"
    ]
    """<p>The current status of the pipeline execution's retained artifacts. Use this value to monitor deletion after calling DeletePipelineExecutionArtifacts. This field is absent for executions that do not participate in retained-artifact lifecycle management.</p>"""
    artifacts_persistence_expires_at: NotRequired["datetime.datetime"]
    """<p>The timestamp when the pipeline execution's retained artifacts expire. This field is present after an expiration time has been assigned to the execution.</p>"""
    compute_node_execution_details: "capo_iotsitewise.types.compute_node_execution_details_list.ComputeNodeExecutionDetailsList"
    """<p>A list of compute node execution details within this pipeline execution.</p>"""
    next_token: NotRequired["capo_iotsitewise.types.pagination_token.PaginationToken"]
    """<p>The token to be used for the next set of paginated results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribePipelineExecutionResponse) -> dict:
    out: dict = {}
    out["pipelineExecutionId"] = value["pipeline_execution_id"]
    out["pipelineName"] = value["pipeline_name"]
    out["workspaceName"] = value["workspace_name"]
    out["pipelineVersion"] = value["pipeline_version"]
    import capo_iotsitewise.types.pipeline_execution_status

    out["status"] = capo_iotsitewise.types.pipeline_execution_status.serialize_json(
        value["status"]
    )
    if "start_time" in value:
        import capo_iotsitewise.types._prelude.timestamp

        out["startTime"] = capo_iotsitewise.types._prelude.timestamp.serialize_json(
            value["start_time"]
        )
    if "end_time" in value:
        import capo_iotsitewise.types._prelude.timestamp

        out["endTime"] = capo_iotsitewise.types._prelude.timestamp.serialize_json(
            value["end_time"]
        )
    import capo_iotsitewise.types.execution_environment_variables

    out["requestEnvironmentVariables"] = (
        capo_iotsitewise.types.execution_environment_variables.serialize_json(
            value["request_environment_variables"]
        )
    )
    if "request_mount_overrides" in value:
        import capo_iotsitewise.types.mount_overrides

        out["requestMountOverrides"] = (
            capo_iotsitewise.types.mount_overrides.serialize_json(
                value["request_mount_overrides"]
            )
        )
    if "execution_priority" in value:
        out["executionPriority"] = value["execution_priority"]
    if "artifacts_persistence_configuration" in value:
        import capo_iotsitewise.types.artifacts_persistence_configuration

        out["artifactsPersistenceConfiguration"] = (
            capo_iotsitewise.types.artifacts_persistence_configuration.serialize_json(
                value["artifacts_persistence_configuration"]
            )
        )
    if "artifacts_persistence_status" in value:
        import capo_iotsitewise.types.artifacts_persistence_status

        out["artifactsPersistenceStatus"] = (
            capo_iotsitewise.types.artifacts_persistence_status.serialize_json(
                value["artifacts_persistence_status"]
            )
        )
    if "artifacts_persistence_expires_at" in value:
        import capo_iotsitewise.types._prelude.timestamp

        out["artifactsPersistenceExpiresAt"] = (
            capo_iotsitewise.types._prelude.timestamp.serialize_json(
                value["artifacts_persistence_expires_at"]
            )
        )
    import capo_iotsitewise.types.compute_node_execution_details_list

    out["computeNodeExecutionDetails"] = (
        capo_iotsitewise.types.compute_node_execution_details_list.serialize_json(
            value["compute_node_execution_details"]
        )
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> DescribePipelineExecutionResponse:
    out: DescribePipelineExecutionResponse = {}  # type: ignore[typeddict-item]
    if data.get("pipelineExecutionId") is not None:
        out["pipeline_execution_id"] = data["pipelineExecutionId"]
    else:
        out["pipeline_execution_id"] = ""
    if data.get("pipelineName") is not None:
        out["pipeline_name"] = data["pipelineName"]
    else:
        out["pipeline_name"] = ""
    if data.get("workspaceName") is not None:
        out["workspace_name"] = data["workspaceName"]
    else:
        out["workspace_name"] = ""
    if data.get("pipelineVersion") is not None:
        out["pipeline_version"] = data["pipelineVersion"]
    else:
        out["pipeline_version"] = ""
    if data.get("status") is not None:
        import capo_iotsitewise.types.pipeline_execution_status

        out["status"] = (
            capo_iotsitewise.types.pipeline_execution_status.deserialize_json(
                data["status"]
            )
        )
    else:
        raise DeserializationError("DescribePipelineExecutionResponse.status required")
    if data.get("startTime") is not None:
        import capo_iotsitewise.types._prelude.timestamp

        out["start_time"] = capo_iotsitewise.types._prelude.timestamp.deserialize_json(
            data["startTime"]
        )
    if data.get("endTime") is not None:
        import capo_iotsitewise.types._prelude.timestamp

        out["end_time"] = capo_iotsitewise.types._prelude.timestamp.deserialize_json(
            data["endTime"]
        )
    if data.get("requestEnvironmentVariables") is not None:
        import capo_iotsitewise.types.execution_environment_variables

        out["request_environment_variables"] = (
            capo_iotsitewise.types.execution_environment_variables.deserialize_json(
                data["requestEnvironmentVariables"]
            )
        )
    else:
        raise DeserializationError(
            "DescribePipelineExecutionResponse.request_environment_variables required"
        )
    if data.get("requestMountOverrides") is not None:
        import capo_iotsitewise.types.mount_overrides

        out["request_mount_overrides"] = (
            capo_iotsitewise.types.mount_overrides.deserialize_json(
                data["requestMountOverrides"]
            )
        )
    if data.get("executionPriority") is not None:
        out["execution_priority"] = data["executionPriority"]
    if data.get("artifactsPersistenceConfiguration") is not None:
        import capo_iotsitewise.types.artifacts_persistence_configuration

        out["artifacts_persistence_configuration"] = (
            capo_iotsitewise.types.artifacts_persistence_configuration.deserialize_json(
                data["artifactsPersistenceConfiguration"]
            )
        )
    if data.get("artifactsPersistenceStatus") is not None:
        import capo_iotsitewise.types.artifacts_persistence_status

        out["artifacts_persistence_status"] = (
            capo_iotsitewise.types.artifacts_persistence_status.deserialize_json(
                data["artifactsPersistenceStatus"]
            )
        )
    if data.get("artifactsPersistenceExpiresAt") is not None:
        import capo_iotsitewise.types._prelude.timestamp

        out["artifacts_persistence_expires_at"] = (
            capo_iotsitewise.types._prelude.timestamp.deserialize_json(
                data["artifactsPersistenceExpiresAt"]
            )
        )
    if data.get("computeNodeExecutionDetails") is not None:
        import capo_iotsitewise.types.compute_node_execution_details_list

        out["compute_node_execution_details"] = (
            capo_iotsitewise.types.compute_node_execution_details_list.deserialize_json(
                data["computeNodeExecutionDetails"]
            )
        )
    else:
        out["compute_node_execution_details"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


def redact_sensitive(value: DescribePipelineExecutionResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "request_environment_variables" in value:
        out["request_environment_variables"] = "*** Sensitive Data Redacted ***"
    if "compute_node_execution_details" in value:
        import capo_iotsitewise.types.compute_node_execution_details_list

        out["compute_node_execution_details"] = (
            capo_iotsitewise.types.compute_node_execution_details_list.redact_sensitive(
                value["compute_node_execution_details"]
            )
        )
    return out
