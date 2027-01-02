"""Generated from Smithy shape ``com.amazonaws.bedrockagentruntime#BedrockModelConfigurations``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agent_runtime.types.performance_configuration


class BedrockModelConfigurations(TypedDict, closed=True):
    performance_config: NotRequired[
        "capo_bedrock_agent_runtime.types.performance_configuration.PerformanceConfiguration"
    ]
    """<p>The performance configuration for the model.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BedrockModelConfigurations) -> dict:
    out: dict = {}
    if "performance_config" in value:
        import capo_bedrock_agent_runtime.types.performance_configuration

        out["performanceConfig"] = (
            capo_bedrock_agent_runtime.types.performance_configuration._serialize_json(
                value["performance_config"]
            )
        )
    return out
