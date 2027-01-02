"""Generated from Smithy shape ``com.amazonaws.sagemaker#ActionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.action_arn
    import capo_sagemaker.types.action_source
    import capo_sagemaker.types.action_status
    import capo_sagemaker.types.experiment_entity_name
    import capo_sagemaker.types.string64
    import capo_sagemaker.types.timestamp


class ActionSummary(TypedDict, closed=True):
    action_arn: NotRequired["capo_sagemaker.types.action_arn.ActionArn"]
    """<p>The Amazon Resource Name (ARN) of the action.</p>"""
    action_name: NotRequired[
        "capo_sagemaker.types.experiment_entity_name.ExperimentEntityName"
    ]
    """<p>The name of the action.</p>"""
    source: NotRequired["capo_sagemaker.types.action_source.ActionSource"]
    """<p>The source of the action.</p>"""
    action_type: NotRequired["capo_sagemaker.types.string64.String64"]
    """<p>The type of the action.</p>"""
    status: NotRequired["capo_sagemaker.types.action_status.ActionStatus"]
    """<p>The status of the action.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>When the action was created.</p>"""
    last_modified_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>When the action was last modified.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ActionSummary:
    out: ActionSummary = {}  # type: ignore[typeddict-item]
    if data.get("ActionArn") is not None:
        out["action_arn"] = data["ActionArn"]
    if data.get("ActionName") is not None:
        out["action_name"] = data["ActionName"]
    if data.get("Source") is not None:
        import capo_sagemaker.types.action_source

        out["source"] = capo_sagemaker.types.action_source._deserialize_aws_json_1_1(
            data["Source"]
        )
    if data.get("ActionType") is not None:
        out["action_type"] = data["ActionType"]
    if data.get("Status") is not None:
        import capo_sagemaker.types.action_status

        out["status"] = capo_sagemaker.types.action_status._deserialize_aws_json_1_1(
            data["Status"]
        )
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("LastModifiedTime") is not None:
        import capo_sagemaker.types.timestamp

        out["last_modified_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    return out
