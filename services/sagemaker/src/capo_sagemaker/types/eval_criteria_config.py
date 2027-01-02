"""Generated from Smithy shape ``com.amazonaws.sagemaker#EvalCriteriaConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.model_monitor_sampling
    import capo_sagemaker.types.string


class EvalCriteriaConfig(TypedDict, closed=True):
    eval_criteria_arn: NotRequired["capo_sagemaker.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the Eval Criteria, a SageMaker AI hub content resource. The ARN can end with a version in the form <code>major.minor.patch</code>.</p>"""
    eval_criteria_version: NotRequired["capo_sagemaker.types.string.String"]
    """<p>The version of the Eval Criteria, in the form <code>major.minor.patch</code>. Each part is 1 to 4 digits.</p>"""
    sampling: NotRequired[
        "capo_sagemaker.types.model_monitor_sampling.ModelMonitorSampling"
    ]
    """<p>The sampling settings that every evaluator under the Eval Criteria shares.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EvalCriteriaConfig) -> dict:
    out: dict = {}
    if "eval_criteria_arn" in value:
        out["EvalCriteriaArn"] = value["eval_criteria_arn"]
    if "eval_criteria_version" in value:
        out["EvalCriteriaVersion"] = value["eval_criteria_version"]
    if "sampling" in value:
        import capo_sagemaker.types.model_monitor_sampling

        out["Sampling"] = (
            capo_sagemaker.types.model_monitor_sampling._serialize_aws_json_1_1(
                value["sampling"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> EvalCriteriaConfig:
    out: EvalCriteriaConfig = {}  # type: ignore[typeddict-item]
    if data.get("EvalCriteriaArn") is not None:
        out["eval_criteria_arn"] = data["EvalCriteriaArn"]
    if data.get("EvalCriteriaVersion") is not None:
        out["eval_criteria_version"] = data["EvalCriteriaVersion"]
    if data.get("Sampling") is not None:
        import capo_sagemaker.types.model_monitor_sampling

        out["sampling"] = (
            capo_sagemaker.types.model_monitor_sampling._deserialize_aws_json_1_1(
                data["Sampling"]
            )
        )
    return out
