"""Generated from Smithy shape ``com.amazonaws.sagemaker#ProfilerRuleEvaluationStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.processing_job_arn
    import capo_sagemaker.types.rule_configuration_name
    import capo_sagemaker.types.rule_evaluation_status
    import capo_sagemaker.types.status_details
    import capo_sagemaker.types.timestamp


class ProfilerRuleEvaluationStatus(TypedDict, closed=True):
    rule_configuration_name: NotRequired[
        "capo_sagemaker.types.rule_configuration_name.RuleConfigurationName"
    ]
    """<p>The name of the rule configuration.</p>"""
    rule_evaluation_job_arn: NotRequired[
        "capo_sagemaker.types.processing_job_arn.ProcessingJobArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the rule evaluation job.</p>"""
    rule_evaluation_status: NotRequired[
        "capo_sagemaker.types.rule_evaluation_status.RuleEvaluationStatus"
    ]
    """<p>Status of the rule evaluation.</p>"""
    status_details: NotRequired["capo_sagemaker.types.status_details.StatusDetails"]
    """<p>Details from the rule evaluation.</p>"""
    last_modified_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>Timestamp when the rule evaluation status was last modified.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ProfilerRuleEvaluationStatus:
    out: ProfilerRuleEvaluationStatus = {}  # type: ignore[typeddict-item]
    if data.get("RuleConfigurationName") is not None:
        out["rule_configuration_name"] = data["RuleConfigurationName"]
    if data.get("RuleEvaluationJobArn") is not None:
        out["rule_evaluation_job_arn"] = data["RuleEvaluationJobArn"]
    if data.get("RuleEvaluationStatus") is not None:
        import capo_sagemaker.types.rule_evaluation_status

        out["rule_evaluation_status"] = (
            capo_sagemaker.types.rule_evaluation_status._deserialize_aws_json_1_1(
                data["RuleEvaluationStatus"]
            )
        )
    if data.get("StatusDetails") is not None:
        out["status_details"] = data["StatusDetails"]
    if data.get("LastModifiedTime") is not None:
        import capo_sagemaker.types.timestamp

        out["last_modified_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    return out
