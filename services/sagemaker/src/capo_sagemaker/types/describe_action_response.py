"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeActionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.action_arn
    import capo_sagemaker.types.action_source
    import capo_sagemaker.types.action_status
    import capo_sagemaker.types.experiment_description
    import capo_sagemaker.types.experiment_entity_name_or_arn
    import capo_sagemaker.types.lineage_entity_parameters
    import capo_sagemaker.types.lineage_group_arn
    import capo_sagemaker.types.metadata_properties
    import capo_sagemaker.types.string256
    import capo_sagemaker.types.timestamp
    import capo_sagemaker.types.user_context


class DescribeActionResponse(TypedDict, closed=True):
    action_name: NotRequired[
        "capo_sagemaker.types.experiment_entity_name_or_arn.ExperimentEntityNameOrArn"
    ]
    """<p>The name of the action.</p>"""
    action_arn: NotRequired["capo_sagemaker.types.action_arn.ActionArn"]
    """<p>The Amazon Resource Name (ARN) of the action.</p>"""
    source: NotRequired["capo_sagemaker.types.action_source.ActionSource"]
    """<p>The source of the action.</p>"""
    action_type: NotRequired["capo_sagemaker.types.string256.String256"]
    """<p>The type of the action.</p>"""
    description: NotRequired[
        "capo_sagemaker.types.experiment_description.ExperimentDescription"
    ]
    """<p>The description of the action.</p>"""
    status: NotRequired["capo_sagemaker.types.action_status.ActionStatus"]
    """<p>The status of the action.</p>"""
    properties: NotRequired[
        "capo_sagemaker.types.lineage_entity_parameters.LineageEntityParameters"
    ]
    """<p>A list of the action's properties.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>When the action was created.</p>"""
    created_by: NotRequired["capo_sagemaker.types.user_context.UserContext"]
    last_modified_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>When the action was last modified.</p>"""
    last_modified_by: NotRequired["capo_sagemaker.types.user_context.UserContext"]
    metadata_properties: NotRequired[
        "capo_sagemaker.types.metadata_properties.MetadataProperties"
    ]
    lineage_group_arn: NotRequired[
        "capo_sagemaker.types.lineage_group_arn.LineageGroupArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the lineage group.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeActionResponse:
    out: DescribeActionResponse = {}  # type: ignore[typeddict-item]
    if data.get("ActionName") is not None:
        out["action_name"] = data["ActionName"]
    if data.get("ActionArn") is not None:
        out["action_arn"] = data["ActionArn"]
    if data.get("Source") is not None:
        import capo_sagemaker.types.action_source

        out["source"] = capo_sagemaker.types.action_source._deserialize_aws_json_1_1(
            data["Source"]
        )
    if data.get("ActionType") is not None:
        out["action_type"] = data["ActionType"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Status") is not None:
        import capo_sagemaker.types.action_status

        out["status"] = capo_sagemaker.types.action_status._deserialize_aws_json_1_1(
            data["Status"]
        )
    if data.get("Properties") is not None:
        import capo_sagemaker.types.lineage_entity_parameters

        out["properties"] = (
            capo_sagemaker.types.lineage_entity_parameters._deserialize_aws_json_1_1(
                data["Properties"]
            )
        )
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("CreatedBy") is not None:
        import capo_sagemaker.types.user_context

        out["created_by"] = capo_sagemaker.types.user_context._deserialize_aws_json_1_1(
            data["CreatedBy"]
        )
    if data.get("LastModifiedTime") is not None:
        import capo_sagemaker.types.timestamp

        out["last_modified_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    if data.get("LastModifiedBy") is not None:
        import capo_sagemaker.types.user_context

        out["last_modified_by"] = (
            capo_sagemaker.types.user_context._deserialize_aws_json_1_1(
                data["LastModifiedBy"]
            )
        )
    if data.get("MetadataProperties") is not None:
        import capo_sagemaker.types.metadata_properties

        out["metadata_properties"] = (
            capo_sagemaker.types.metadata_properties._deserialize_aws_json_1_1(
                data["MetadataProperties"]
            )
        )
    if data.get("LineageGroupArn") is not None:
        out["lineage_group_arn"] = data["LineageGroupArn"]
    return out
