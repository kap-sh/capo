"""Generated from Smithy shape ``com.amazonaws.appflow#FlowDefinition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appflow.types.connector_label
    import capo_appflow.types.connector_type
    import capo_appflow.types.created_by
    import capo_appflow.types.date
    import capo_appflow.types.execution_details
    import capo_appflow.types.flow_arn
    import capo_appflow.types.flow_description
    import capo_appflow.types.flow_name
    import capo_appflow.types.flow_status
    import capo_appflow.types.tag_map
    import capo_appflow.types.trigger_type
    import capo_appflow.types.updated_by


class FlowDefinition(TypedDict, closed=True):
    flow_arn: NotRequired["capo_appflow.types.flow_arn.FlowArn"]
    """<p> The flow's Amazon Resource Name (ARN). </p>"""
    description: NotRequired["capo_appflow.types.flow_description.FlowDescription"]
    """<p> A user-entered description of the flow. </p>"""
    flow_name: NotRequired["capo_appflow.types.flow_name.FlowName"]
    """<p> The specified name of the flow. Spaces are not allowed. Use underscores (_) or hyphens (-) only. </p>"""
    flow_status: NotRequired["capo_appflow.types.flow_status.FlowStatus"]
    """<p> Indicates the current status of the flow. </p>"""
    source_connector_type: NotRequired[
        "capo_appflow.types.connector_type.ConnectorType"
    ]
    """<p> Specifies the source connector type, such as Salesforce, Amazon S3, Amplitude, and so on. </p>"""
    source_connector_label: NotRequired[
        "capo_appflow.types.connector_label.ConnectorLabel"
    ]
    """<p>The label of the source connector in the flow.</p>"""
    destination_connector_type: NotRequired[
        "capo_appflow.types.connector_type.ConnectorType"
    ]
    """<p> Specifies the destination connector type, such as Salesforce, Amazon S3, Amplitude, and so on. </p>"""
    destination_connector_label: NotRequired[
        "capo_appflow.types.connector_label.ConnectorLabel"
    ]
    """<p>The label of the destination connector in the flow.</p>"""
    trigger_type: NotRequired["capo_appflow.types.trigger_type.TriggerType"]
    """<p> Specifies the type of flow trigger. This can be <code>OnDemand</code>, <code>Scheduled</code>, or <code>Event</code>. </p>"""
    created_at: NotRequired["capo_appflow.types.date.Date"]
    """<p> Specifies when the flow was created. </p>"""
    last_updated_at: NotRequired["capo_appflow.types.date.Date"]
    """<p> Specifies when the flow was last updated. </p>"""
    created_by: NotRequired["capo_appflow.types.created_by.CreatedBy"]
    """<p> The ARN of the user who created the flow. </p>"""
    last_updated_by: NotRequired["capo_appflow.types.updated_by.UpdatedBy"]
    """<p> Specifies the account user name that most recently updated the flow. </p>"""
    tags: NotRequired["capo_appflow.types.tag_map.TagMap"]
    """<p> The tags used to organize, track, or control access for your flow. </p>"""
    last_run_execution_details: NotRequired[
        "capo_appflow.types.execution_details.ExecutionDetails"
    ]
    """<p> Describes the details of the most recent flow run. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FlowDefinition:
    out: FlowDefinition = {}  # type: ignore[typeddict-item]
    if data.get("flowArn") is not None:
        out["flow_arn"] = data["flowArn"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("flowName") is not None:
        out["flow_name"] = data["flowName"]
    if data.get("flowStatus") is not None:
        import capo_appflow.types.flow_status

        out["flow_status"] = capo_appflow.types.flow_status._deserialize_json(
            data["flowStatus"]
        )
    if data.get("sourceConnectorType") is not None:
        import capo_appflow.types.connector_type

        out["source_connector_type"] = (
            capo_appflow.types.connector_type._deserialize_json(
                data["sourceConnectorType"]
            )
        )
    if data.get("sourceConnectorLabel") is not None:
        out["source_connector_label"] = data["sourceConnectorLabel"]
    if data.get("destinationConnectorType") is not None:
        import capo_appflow.types.connector_type

        out["destination_connector_type"] = (
            capo_appflow.types.connector_type._deserialize_json(
                data["destinationConnectorType"]
            )
        )
    if data.get("destinationConnectorLabel") is not None:
        out["destination_connector_label"] = data["destinationConnectorLabel"]
    if data.get("triggerType") is not None:
        import capo_appflow.types.trigger_type

        out["trigger_type"] = capo_appflow.types.trigger_type._deserialize_json(
            data["triggerType"]
        )
    if data.get("createdAt") is not None:
        import capo_appflow.types.date

        out["created_at"] = capo_appflow.types.date._deserialize_json(data["createdAt"])
    if data.get("lastUpdatedAt") is not None:
        import capo_appflow.types.date

        out["last_updated_at"] = capo_appflow.types.date._deserialize_json(
            data["lastUpdatedAt"]
        )
    if data.get("createdBy") is not None:
        out["created_by"] = data["createdBy"]
    if data.get("lastUpdatedBy") is not None:
        out["last_updated_by"] = data["lastUpdatedBy"]
    if data.get("tags") is not None:
        import capo_appflow.types.tag_map

        out["tags"] = capo_appflow.types.tag_map._deserialize_json(data["tags"])
    if data.get("lastRunExecutionDetails") is not None:
        import capo_appflow.types.execution_details

        out["last_run_execution_details"] = (
            capo_appflow.types.execution_details._deserialize_json(
                data["lastRunExecutionDetails"]
            )
        )
    return out
