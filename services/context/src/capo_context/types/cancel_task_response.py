"""Generated from Smithy shape ``com.amazonaws.context#CancelTaskResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_context.types.agent_context_identifier
    import capo_context.types.task_arn
    import capo_context.types.task_description
    import capo_context.types.task_id
    import capo_context.types.task_input_configuration_summary
    import capo_context.types.task_output_list
    import capo_context.types.task_statistics
    import capo_context.types.task_status
    import capo_context.types.task_status_message
    import capo_context.types.task_status_reason_code
    import capo_context.types.task_type


class CancelTaskResponse(TypedDict, closed=True):
    id: "capo_context.types.task_id.TaskId"
    """<p>The ID of the task. Pass it as <code>taskId</code> to GetTask or CancelTask.</p>"""
    arn: "capo_context.types.task_arn.TaskArn"
    """<p>The Amazon Resource Name (ARN) of the task.</p>"""
    agent_context_id: (
        "capo_context.types.agent_context_identifier.AgentContextIdentifier"
    )
    """<p>The agent context's ID.</p>"""
    type: "capo_context.types.task_type.TaskType"
    """<p>The type of the task. It is set by the <code>inputConfiguration</code> member that the task was started with: <code>IMPORT_DATA_DICTIONARY</code>, <code>IMPORT_VERIFIED_QUERIES</code>, or <code>IMPORT_ONTOLOGY</code>.</p>"""
    status: "capo_context.types.task_status.TaskStatus"
    """<p>The status of the task. A task moves from <code>PENDING</code> to <code>IN_PROGRESS</code> and ends <code>COMPLETED</code>, <code>FAILED</code>, or <code>CANCELLED</code>. After CancelTask, it is <code>CANCELLING</code> until it stops.</p>"""
    description: NotRequired["capo_context.types.task_description.TaskDescription"]
    """<p>The description of the task, as given to StartTask.</p>"""
    created_at: "datetime.datetime"
    """<p>The date and time when the task was created.</p>"""
    updated_at: "datetime.datetime"
    """<p>The date and time when the task was last updated, such as when its status changed. Equal to <code>createdAt</code> until the task first changes.</p>"""
    status_reason_code: NotRequired[
        "capo_context.types.task_status_reason_code.TaskStatusReasonCode"
    ]
    """<p>The code for why the task failed. Present only when <code>status</code> is <code>FAILED</code>.</p> <p>Valid values:</p> <ul> <li> <p> <code>GRAPH_NOT_ACTIVE</code> - The agent context was deleted, or was not yet available, while the task ran.</p> </li> <li> <p> <code>ONTOLOGY_INVALID</code> - An ontology is missing, has no loadable source, or its source is unsafe or too large.</p> </li> <li> <p> <code>ONTOLOGY_IMPORT_UNAVAILABLE</code> - An ontology couldn't be imported because of a temporary problem. Start a new task.</p> </li> <li> <p> <code>ONTOLOGY_ALREADY_IMPORTED</code> - This ontology version is already imported into the agent context.</p> </li> </ul>"""
    status_message: NotRequired[
        "capo_context.types.task_status_message.TaskStatusMessage"
    ]
    """<p>The reason the task failed. Present only when status is FAILED.</p>"""
    statistics: NotRequired["capo_context.types.task_statistics.TaskStatistics"]
    """<p>Counts of the documents that the task analyzed and the change sets that it created. The counts are final once the task is <code>COMPLETED</code>, <code>FAILED</code>, or <code>CANCELLED</code>.</p>"""
    input_configuration: "capo_context.types.task_input_configuration_summary.TaskInputConfigurationSummary"
    """<p>A summary of the input that the task was started with. Each document is returned as its name, size, and content type, not its content, and each ontology is returned as its ARN and, if set, its version.</p>"""
    outputs: NotRequired["capo_context.types.task_output_list.TaskOutputList"]
    """<p>What the task created, in creation order. Set when it finishes.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CancelTaskResponse) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    out["arn"] = value["arn"]
    out["agentContextId"] = value["agent_context_id"]
    import capo_context.types.task_type

    out["type"] = capo_context.types.task_type.serialize_cbor(value["type"])
    import capo_context.types.task_status

    out["status"] = capo_context.types.task_status.serialize_cbor(value["status"])
    if "description" in value:
        out["description"] = value["description"]
    import capo_context.types._prelude.timestamp

    out["createdAt"] = capo_context.types._prelude.timestamp.serialize_cbor(
        value["created_at"]
    )
    import capo_context.types._prelude.timestamp

    out["updatedAt"] = capo_context.types._prelude.timestamp.serialize_cbor(
        value["updated_at"]
    )
    if "status_reason_code" in value:
        import capo_context.types.task_status_reason_code

        out["statusReasonCode"] = (
            capo_context.types.task_status_reason_code.serialize_cbor(
                value["status_reason_code"]
            )
        )
    if "status_message" in value:
        out["statusMessage"] = value["status_message"]
    if "statistics" in value:
        import capo_context.types.task_statistics

        out["statistics"] = capo_context.types.task_statistics.serialize_cbor(
            value["statistics"]
        )
    import capo_context.types.task_input_configuration_summary

    out["inputConfiguration"] = (
        capo_context.types.task_input_configuration_summary.serialize_cbor(
            value["input_configuration"]
        )
    )
    if "outputs" in value:
        import capo_context.types.task_output_list

        out["outputs"] = capo_context.types.task_output_list.serialize_cbor(
            value["outputs"]
        )
    return out


def deserialize_cbor(data: dict) -> CancelTaskResponse:
    out: CancelTaskResponse = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    if data.get("agentContextId") is not None:
        out["agent_context_id"] = data["agentContextId"]
    else:
        out["agent_context_id"] = ""
    if data.get("type") is not None:
        import capo_context.types.task_type

        out["type"] = capo_context.types.task_type.deserialize_cbor(data["type"])
    else:
        import typing

        out["type"] = typing.cast("capo_context.types.task_type.TaskType", "")
    if data.get("status") is not None:
        import capo_context.types.task_status

        out["status"] = capo_context.types.task_status.deserialize_cbor(data["status"])
    else:
        import typing

        out["status"] = typing.cast("capo_context.types.task_status.TaskStatus", "")
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("createdAt") is not None:
        import capo_context.types._prelude.timestamp

        out["created_at"] = capo_context.types._prelude.timestamp.deserialize_cbor(
            data["createdAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("updatedAt") is not None:
        import capo_context.types._prelude.timestamp

        out["updated_at"] = capo_context.types._prelude.timestamp.deserialize_cbor(
            data["updatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("statusReasonCode") is not None:
        import capo_context.types.task_status_reason_code

        out["status_reason_code"] = (
            capo_context.types.task_status_reason_code.deserialize_cbor(
                data["statusReasonCode"]
            )
        )
    if data.get("statusMessage") is not None:
        out["status_message"] = data["statusMessage"]
    if data.get("statistics") is not None:
        import capo_context.types.task_statistics

        out["statistics"] = capo_context.types.task_statistics.deserialize_cbor(
            data["statistics"]
        )
    if data.get("inputConfiguration") is not None:
        import capo_context.types.task_input_configuration_summary

        out["input_configuration"] = (
            capo_context.types.task_input_configuration_summary.deserialize_cbor(
                data["inputConfiguration"]
            )
        )
    else:
        out["input_configuration"] = {"$unknown": {"name": ""}}
    if data.get("outputs") is not None:
        import capo_context.types.task_output_list

        out["outputs"] = capo_context.types.task_output_list.deserialize_cbor(
            data["outputs"]
        )
    return out


def redact_sensitive(value: CancelTaskResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    if "status_message" in value:
        out["status_message"] = "*** Sensitive Data Redacted ***"
    if "input_configuration" in value:
        import capo_context.types.task_input_configuration_summary

        out["input_configuration"] = (
            capo_context.types.task_input_configuration_summary.redact_sensitive(
                value["input_configuration"]
            )
        )
    return out
