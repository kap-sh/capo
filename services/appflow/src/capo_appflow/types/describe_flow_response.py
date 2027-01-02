"""Generated from Smithy shape ``com.amazonaws.appflow#DescribeFlowResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appflow.types.created_by
    import capo_appflow.types.date
    import capo_appflow.types.destination_flow_config_list
    import capo_appflow.types.execution_details
    import capo_appflow.types.flow_arn
    import capo_appflow.types.flow_description
    import capo_appflow.types.flow_name
    import capo_appflow.types.flow_status
    import capo_appflow.types.flow_status_message
    import capo_appflow.types.kms_arn
    import capo_appflow.types.long
    import capo_appflow.types.metadata_catalog_config
    import capo_appflow.types.metadata_catalog_details
    import capo_appflow.types.source_flow_config
    import capo_appflow.types.tag_map
    import capo_appflow.types.tasks
    import capo_appflow.types.trigger_config
    import capo_appflow.types.updated_by


class DescribeFlowResponse(TypedDict, closed=True):
    flow_arn: NotRequired["capo_appflow.types.flow_arn.FlowArn"]
    """<p> The flow's Amazon Resource Name (ARN). </p>"""
    description: NotRequired["capo_appflow.types.flow_description.FlowDescription"]
    """<p> A description of the flow. </p>"""
    flow_name: NotRequired["capo_appflow.types.flow_name.FlowName"]
    """<p> The specified name of the flow. Spaces are not allowed. Use underscores (_) or hyphens (-) only. </p>"""
    kms_arn: NotRequired["capo_appflow.types.kms_arn.KMSArn"]
    """<p> The ARN (Amazon Resource Name) of the Key Management Service (KMS) key you provide for encryption. This is required if you do not want to use the Amazon AppFlow-managed KMS key. If you don't provide anything here, Amazon AppFlow uses the Amazon AppFlow-managed KMS key. </p>"""
    flow_status: NotRequired["capo_appflow.types.flow_status.FlowStatus"]
    """<p> Indicates the current status of the flow. </p>"""
    flow_status_message: NotRequired[
        "capo_appflow.types.flow_status_message.FlowStatusMessage"
    ]
    """<p> Contains an error message if the flow status is in a suspended or error state. This applies only to scheduled or event-triggered flows. </p>"""
    source_flow_config: NotRequired[
        "capo_appflow.types.source_flow_config.SourceFlowConfig"
    ]
    """<p> The configuration that controls how Amazon AppFlow retrieves data from the source connector. </p>"""
    destination_flow_config_list: NotRequired[
        "capo_appflow.types.destination_flow_config_list.DestinationFlowConfigList"
    ]
    """<p> The configuration that controls how Amazon AppFlow transfers data to the destination connector. </p>"""
    last_run_execution_details: NotRequired[
        "capo_appflow.types.execution_details.ExecutionDetails"
    ]
    """<p> Describes the details of the most recent flow run. </p>"""
    trigger_config: NotRequired["capo_appflow.types.trigger_config.TriggerConfig"]
    """<p> The trigger settings that determine how and when the flow runs. </p>"""
    tasks: NotRequired["capo_appflow.types.tasks.Tasks"]
    """<p> A list of tasks that Amazon AppFlow performs while transferring the data in the flow run. </p>"""
    created_at: NotRequired["capo_appflow.types.date.Date"]
    """<p> Specifies when the flow was created. </p>"""
    last_updated_at: NotRequired["capo_appflow.types.date.Date"]
    """<p> Specifies when the flow was last updated. </p>"""
    created_by: NotRequired["capo_appflow.types.created_by.CreatedBy"]
    """<p> The ARN of the user who created the flow. </p>"""
    last_updated_by: NotRequired["capo_appflow.types.updated_by.UpdatedBy"]
    """<p> Specifies the user name of the account that performed the most recent update. </p>"""
    tags: NotRequired["capo_appflow.types.tag_map.TagMap"]
    """<p> The tags used to organize, track, or control access for your flow. </p>"""
    metadata_catalog_config: NotRequired[
        "capo_appflow.types.metadata_catalog_config.MetadataCatalogConfig"
    ]
    """<p>Specifies the configuration that Amazon AppFlow uses when it catalogs the data that's transferred by the associated flow. When Amazon AppFlow catalogs the data from a flow, it stores metadata in a data catalog.</p>"""
    last_run_metadata_catalog_details: NotRequired[
        "capo_appflow.types.metadata_catalog_details.MetadataCatalogDetails"
    ]
    """<p>Describes the metadata catalog, metadata table, and data partitions that Amazon AppFlow used for the associated flow run.</p>"""
    schema_version: NotRequired["capo_appflow.types.long.Long"]
    """<p>The version number of your data schema. Amazon AppFlow assigns this version number. The version number increases by one when you change any of the following settings in your flow configuration:</p> <ul> <li> <p>Source-to-destination field mappings</p> </li> <li> <p>Field data types</p> </li> <li> <p>Partition keys</p> </li> </ul>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeFlowResponse:
    out: DescribeFlowResponse = {}  # type: ignore[typeddict-item]
    if data.get("flowArn") is not None:
        out["flow_arn"] = data["flowArn"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("flowName") is not None:
        out["flow_name"] = data["flowName"]
    if data.get("kmsArn") is not None:
        out["kms_arn"] = data["kmsArn"]
    if data.get("flowStatus") is not None:
        import capo_appflow.types.flow_status

        out["flow_status"] = capo_appflow.types.flow_status._deserialize_json(
            data["flowStatus"]
        )
    if data.get("flowStatusMessage") is not None:
        out["flow_status_message"] = data["flowStatusMessage"]
    if data.get("sourceFlowConfig") is not None:
        import capo_appflow.types.source_flow_config

        out["source_flow_config"] = (
            capo_appflow.types.source_flow_config._deserialize_json(
                data["sourceFlowConfig"]
            )
        )
    if data.get("destinationFlowConfigList") is not None:
        import capo_appflow.types.destination_flow_config_list

        out["destination_flow_config_list"] = (
            capo_appflow.types.destination_flow_config_list._deserialize_json(
                data["destinationFlowConfigList"]
            )
        )
    if data.get("lastRunExecutionDetails") is not None:
        import capo_appflow.types.execution_details

        out["last_run_execution_details"] = (
            capo_appflow.types.execution_details._deserialize_json(
                data["lastRunExecutionDetails"]
            )
        )
    if data.get("triggerConfig") is not None:
        import capo_appflow.types.trigger_config

        out["trigger_config"] = capo_appflow.types.trigger_config._deserialize_json(
            data["triggerConfig"]
        )
    if data.get("tasks") is not None:
        import capo_appflow.types.tasks

        out["tasks"] = capo_appflow.types.tasks._deserialize_json(data["tasks"])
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
    if data.get("metadataCatalogConfig") is not None:
        import capo_appflow.types.metadata_catalog_config

        out["metadata_catalog_config"] = (
            capo_appflow.types.metadata_catalog_config._deserialize_json(
                data["metadataCatalogConfig"]
            )
        )
    if data.get("lastRunMetadataCatalogDetails") is not None:
        import capo_appflow.types.metadata_catalog_details

        out["last_run_metadata_catalog_details"] = (
            capo_appflow.types.metadata_catalog_details._deserialize_json(
                data["lastRunMetadataCatalogDetails"]
            )
        )
    if data.get("schemaVersion") is not None:
        out["schema_version"] = data["schemaVersion"]
    return out
