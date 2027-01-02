"""Generated from Smithy shape ``com.amazonaws.configservice#EvaluationModeConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.evaluation_mode


class EvaluationModeConfiguration(TypedDict, closed=True):
    mode: NotRequired["capo_config_service.types.evaluation_mode.EvaluationMode"]
    """<p>The mode of an evaluation. The valid values are Detective or Proactive.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EvaluationModeConfiguration) -> dict:
    out: dict = {}
    if "mode" in value:
        import capo_config_service.types.evaluation_mode

        out["Mode"] = capo_config_service.types.evaluation_mode._serialize_aws_json_1_1(
            value["mode"]
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> EvaluationModeConfiguration:
    out: EvaluationModeConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("Mode") is not None:
        import capo_config_service.types.evaluation_mode

        out["mode"] = (
            capo_config_service.types.evaluation_mode._deserialize_aws_json_1_1(
                data["Mode"]
            )
        )
    return out
