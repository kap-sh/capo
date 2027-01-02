"""Generated from Smithy shape ``com.amazonaws.sagemaker#HumanLoopActivationConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.human_loop_activation_conditions_config


class HumanLoopActivationConfig(TypedDict, closed=True):
    human_loop_activation_conditions_config: NotRequired[
        "capo_sagemaker.types.human_loop_activation_conditions_config.HumanLoopActivationConditionsConfig"
    ]
    """<p>Container structure for defining under what conditions SageMaker creates a human loop.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: HumanLoopActivationConfig) -> dict:
    out: dict = {}
    if "human_loop_activation_conditions_config" in value:
        import capo_sagemaker.types.human_loop_activation_conditions_config

        out["HumanLoopActivationConditionsConfig"] = (
            capo_sagemaker.types.human_loop_activation_conditions_config._serialize_aws_json_1_1(
                value["human_loop_activation_conditions_config"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> HumanLoopActivationConfig:
    out: HumanLoopActivationConfig = {}  # type: ignore[typeddict-item]
    if data.get("HumanLoopActivationConditionsConfig") is not None:
        import capo_sagemaker.types.human_loop_activation_conditions_config

        out["human_loop_activation_conditions_config"] = (
            capo_sagemaker.types.human_loop_activation_conditions_config._deserialize_aws_json_1_1(
                data["HumanLoopActivationConditionsConfig"]
            )
        )
    return out
