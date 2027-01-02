"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#PromptCachingConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.prompt_caching_mode


class PromptCachingConfiguration(TypedDict, closed=True):
    mode: "capo_bedrock_agentcore_control.types.prompt_caching_mode.PromptCachingMode"
    """<p> The prompt caching mode for the evaluator's model calls. Valid values are:</p> <ul> <li> <p> <code>MODEL_DEFAULT</code> – The service doesn't add cache points, and the model's own caching behavior applies.</p> </li> <li> <p> <code>SERVICE_MANAGED</code> – The service manages prompt caching for the evaluator's model calls.</p> </li> <li> <p> <code>DISABLED</code> – The service turns off prompt caching for models that support it.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PromptCachingConfiguration) -> dict:
    out: dict = {}
    import capo_bedrock_agentcore_control.types.prompt_caching_mode

    out["mode"] = (
        capo_bedrock_agentcore_control.types.prompt_caching_mode._serialize_json(
            value["mode"]
        )
    )
    return out


def _deserialize_json(data: dict) -> PromptCachingConfiguration:
    out: PromptCachingConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("mode") is not None:
        import capo_bedrock_agentcore_control.types.prompt_caching_mode

        out["mode"] = (
            capo_bedrock_agentcore_control.types.prompt_caching_mode._deserialize_json(
                data["mode"]
            )
        )
    else:
        import typing

        out["mode"] = typing.cast(
            "capo_bedrock_agentcore_control.types.prompt_caching_mode.PromptCachingMode",
            "",
        )
    return out
