"""Generated from Smithy shape ``com.amazonaws.configservice#ResourceEvaluation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.date
    import capo_config_service.types.evaluation_mode
    import capo_config_service.types.resource_evaluation_id


class ResourceEvaluation(TypedDict, closed=True):
    resource_evaluation_id: NotRequired[
        "capo_config_service.types.resource_evaluation_id.ResourceEvaluationId"
    ]
    """<p>The ResourceEvaluationId of a evaluation.</p>"""
    evaluation_mode: NotRequired[
        "capo_config_service.types.evaluation_mode.EvaluationMode"
    ]
    """<p>The mode of an evaluation. The valid values are Detective or Proactive.</p>"""
    evaluation_start_timestamp: NotRequired["capo_config_service.types.date.Date"]
    """<p>The starting time of an execution.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ResourceEvaluation:
    out: ResourceEvaluation = {}  # type: ignore[typeddict-item]
    if data.get("ResourceEvaluationId") is not None:
        out["resource_evaluation_id"] = data["ResourceEvaluationId"]
    if data.get("EvaluationMode") is not None:
        import capo_config_service.types.evaluation_mode

        out["evaluation_mode"] = (
            capo_config_service.types.evaluation_mode._deserialize_aws_json_1_1(
                data["EvaluationMode"]
            )
        )
    if data.get("EvaluationStartTimestamp") is not None:
        import capo_config_service.types.date

        out["evaluation_start_timestamp"] = (
            capo_config_service.types.date._deserialize_aws_json_1_1(
                data["EvaluationStartTimestamp"]
            )
        )
    return out
