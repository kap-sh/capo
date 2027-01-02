"""Generated from Smithy shape ``com.amazonaws.iotthingsgraph#FlowExecutionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotthingsgraph.types.flow_execution_id
    import capo_iotthingsgraph.types.flow_execution_status
    import capo_iotthingsgraph.types.timestamp
    import capo_iotthingsgraph.types.urn


class FlowExecutionSummary(TypedDict, closed=True):
    flow_execution_id: NotRequired[
        "capo_iotthingsgraph.types.flow_execution_id.FlowExecutionId"
    ]
    """<p>The ID of the flow execution.</p>"""
    status: NotRequired[
        "capo_iotthingsgraph.types.flow_execution_status.FlowExecutionStatus"
    ]
    """<p>The current status of the flow execution.</p>"""
    system_instance_id: NotRequired["capo_iotthingsgraph.types.urn.Urn"]
    """<p>The ID of the system instance that contains the flow.</p>"""
    flow_template_id: NotRequired["capo_iotthingsgraph.types.urn.Urn"]
    """<p>The ID of the flow.</p>"""
    created_at: NotRequired["capo_iotthingsgraph.types.timestamp.Timestamp"]
    """<p>The date and time when the flow execution summary was created.</p>"""
    updated_at: NotRequired["capo_iotthingsgraph.types.timestamp.Timestamp"]
    """<p>The date and time when the flow execution summary was last updated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> FlowExecutionSummary:
    out: FlowExecutionSummary = {}  # type: ignore[typeddict-item]
    if data.get("flowExecutionId") is not None:
        out["flow_execution_id"] = data["flowExecutionId"]
    if data.get("status") is not None:
        import capo_iotthingsgraph.types.flow_execution_status

        out["status"] = (
            capo_iotthingsgraph.types.flow_execution_status._deserialize_aws_json_1_1(
                data["status"]
            )
        )
    if data.get("systemInstanceId") is not None:
        out["system_instance_id"] = data["systemInstanceId"]
    if data.get("flowTemplateId") is not None:
        out["flow_template_id"] = data["flowTemplateId"]
    if data.get("createdAt") is not None:
        import capo_iotthingsgraph.types.timestamp

        out["created_at"] = (
            capo_iotthingsgraph.types.timestamp._deserialize_aws_json_1_1(
                data["createdAt"]
            )
        )
    if data.get("updatedAt") is not None:
        import capo_iotthingsgraph.types.timestamp

        out["updated_at"] = (
            capo_iotthingsgraph.types.timestamp._deserialize_aws_json_1_1(
                data["updatedAt"]
            )
        )
    return out
