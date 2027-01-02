"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#MantleFoundationModelConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.mantle_foundation_model_model_configuration


class MantleFoundationModelConfiguration(TypedDict, closed=True):
    model_configuration: "capo_bedrock_agent_runtime.types.mantle_foundation_model_model_configuration.MantleFoundationModelModelConfiguration"
    """<p>The model configuration containing the model ARN and project ID.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MantleFoundationModelConfiguration) -> dict:
    out: dict = {}
    import capo_bedrock_agent_runtime.types.mantle_foundation_model_model_configuration

    out["modelConfiguration"] = (
        capo_bedrock_agent_runtime.types.mantle_foundation_model_model_configuration._serialize_json(
            value["model_configuration"]
        )
    )
    return out
