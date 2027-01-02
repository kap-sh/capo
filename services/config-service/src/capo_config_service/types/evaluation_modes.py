"""Generated from Smithy shape ``com.amazonaws.configservice#EvaluationModes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.evaluation_mode_configuration

EvaluationModes: TypeAlias = list[
    "capo_config_service.types.evaluation_mode_configuration.EvaluationModeConfiguration"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EvaluationModes) -> list:
    import capo_config_service.types.evaluation_mode_configuration

    out: list = []
    for item in value:
        out.append(
            capo_config_service.types.evaluation_mode_configuration._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> EvaluationModes:
    import capo_config_service.types.evaluation_mode_configuration

    out: EvaluationModes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.evaluation_mode_configuration._deserialize_aws_json_1_1(
                item
            )
        )
    return out
