"""Generated from Smithy shape ``com.amazonaws.sagemaker#HyperParameterTuningJobStrategyConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.hyperband_strategy_config


class HyperParameterTuningJobStrategyConfig(TypedDict, closed=True):
    hyperband_strategy_config: NotRequired[
        "capo_sagemaker.types.hyperband_strategy_config.HyperbandStrategyConfig"
    ]
    """<p>The configuration for the object that specifies the <code>Hyperband</code> strategy. This parameter is only supported for the <code>Hyperband</code> selection for <code>Strategy</code> within the <code>HyperParameterTuningJobConfig</code> API.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: HyperParameterTuningJobStrategyConfig) -> dict:
    out: dict = {}
    if "hyperband_strategy_config" in value:
        import capo_sagemaker.types.hyperband_strategy_config

        out["HyperbandStrategyConfig"] = (
            capo_sagemaker.types.hyperband_strategy_config._serialize_aws_json_1_1(
                value["hyperband_strategy_config"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> HyperParameterTuningJobStrategyConfig:
    out: HyperParameterTuningJobStrategyConfig = {}  # type: ignore[typeddict-item]
    if data.get("HyperbandStrategyConfig") is not None:
        import capo_sagemaker.types.hyperband_strategy_config

        out["hyperband_strategy_config"] = (
            capo_sagemaker.types.hyperband_strategy_config._deserialize_aws_json_1_1(
                data["HyperbandStrategyConfig"]
            )
        )
    return out
