"""Generated from Smithy shape ``com.amazonaws.configservice#ResourceEvaluationFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.evaluation_context_identifier
    import capo_config_service.types.evaluation_mode
    import capo_config_service.types.time_window


class ResourceEvaluationFilters(TypedDict, closed=True):
    evaluation_mode: NotRequired[
        "capo_config_service.types.evaluation_mode.EvaluationMode"
    ]
    """<p>Filters all resource evaluations results based on an evaluation mode.</p> <important> <p>Currently, <code>DECTECTIVE</code> is not supported as a valid value. Ignore other documentation stating otherwise.</p> </important>"""
    time_window: NotRequired["capo_config_service.types.time_window.TimeWindow"]
    """<p>Returns a <code>TimeWindow</code> object.</p>"""
    evaluation_context_identifier: NotRequired[
        "capo_config_service.types.evaluation_context_identifier.EvaluationContextIdentifier"
    ]
    """<p>Filters evaluations for a given infrastructure deployment. For example: CFN Stack.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ResourceEvaluationFilters) -> dict:
    out: dict = {}
    if "evaluation_mode" in value:
        import capo_config_service.types.evaluation_mode

        out["EvaluationMode"] = (
            capo_config_service.types.evaluation_mode._serialize_aws_json_1_1(
                value["evaluation_mode"]
            )
        )
    if "time_window" in value:
        import capo_config_service.types.time_window

        out["TimeWindow"] = (
            capo_config_service.types.time_window._serialize_aws_json_1_1(
                value["time_window"]
            )
        )
    if "evaluation_context_identifier" in value:
        out["EvaluationContextIdentifier"] = value["evaluation_context_identifier"]
    return out
