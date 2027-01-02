"""Generated from Smithy shape ``com.amazonaws.sagemakertrainingsessionruntime#OptimizerStepConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sagemakertrainingsessionruntime.types.adam_params_config


class OptimizerStepConfig(TypedDict, closed=True):
    adam_params_config: (
        "capo_sagemakertrainingsessionruntime.types.adam_params_config.AdamParamsConfig"
    )
    """<p>The Adam optimizer hyperparameters for this step.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: OptimizerStepConfig) -> dict:
    out: dict = {}
    import capo_sagemakertrainingsessionruntime.types.adam_params_config

    out["adamParamsConfig"] = (
        capo_sagemakertrainingsessionruntime.types.adam_params_config._serialize_json(
            value["adam_params_config"]
        )
    )
    return out
