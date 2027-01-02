"""Generated from Smithy shape ``com.amazonaws.emr#StepSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.action_on_failure
    import capo_emr.types.hadoop_step_config
    import capo_emr.types.step_additional_info
    import capo_emr.types.step_id
    import capo_emr.types.step_status
    import capo_emr.types.string


class StepSummary(TypedDict, closed=True):
    id: NotRequired["capo_emr.types.step_id.StepId"]
    """<p>The identifier of the cluster step.</p>"""
    name: NotRequired["capo_emr.types.string.String"]
    """<p>The name of the cluster step.</p>"""
    config: NotRequired["capo_emr.types.hadoop_step_config.HadoopStepConfig"]
    """<p>The Hadoop job configuration of the cluster step.</p>"""
    action_on_failure: NotRequired["capo_emr.types.action_on_failure.ActionOnFailure"]
    """<p>The action to take when the cluster step fails. Possible values are TERMINATE_CLUSTER, CANCEL_AND_WAIT, and CONTINUE. TERMINATE_JOB_FLOW is available for backward compatibility.</p>"""
    status: NotRequired["capo_emr.types.step_status.StepStatus"]
    """<p>The current execution status details of the cluster step.</p>"""
    log_uri: NotRequired["capo_emr.types.string.String"]
    """<p>The Amazon S3 destination URI for log publishing.</p>"""
    encryption_key_arn: NotRequired["capo_emr.types.string.String"]
    """<p>The KMS key ARN to encrypt the logs published to the given Amazon S3 destination.</p>"""
    additional_info: NotRequired[
        "capo_emr.types.step_additional_info.StepAdditionalInfo"
    ]
    """<p>Additional information about the step, including the YARN application IDs associated with the step and the resource manager that processed it.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StepSummary:
    out: StepSummary = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Config") is not None:
        import capo_emr.types.hadoop_step_config

        out["config"] = capo_emr.types.hadoop_step_config._deserialize_aws_json_1_1(
            data["Config"]
        )
    if data.get("ActionOnFailure") is not None:
        import capo_emr.types.action_on_failure

        out["action_on_failure"] = (
            capo_emr.types.action_on_failure._deserialize_aws_json_1_1(
                data["ActionOnFailure"]
            )
        )
    if data.get("Status") is not None:
        import capo_emr.types.step_status

        out["status"] = capo_emr.types.step_status._deserialize_aws_json_1_1(
            data["Status"]
        )
    if data.get("LogUri") is not None:
        out["log_uri"] = data["LogUri"]
    if data.get("EncryptionKeyArn") is not None:
        out["encryption_key_arn"] = data["EncryptionKeyArn"]
    if data.get("AdditionalInfo") is not None:
        import capo_emr.types.step_additional_info

        out["additional_info"] = (
            capo_emr.types.step_additional_info._deserialize_aws_json_1_1(
                data["AdditionalInfo"]
            )
        )
    return out
