"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#UpdatedAuthorizerConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.authorizer_configuration


class UpdatedAuthorizerConfiguration(TypedDict, closed=True):
    optional_value: NotRequired[
        "capo_bedrock_agentcore_control.types.authorizer_configuration.AuthorizerConfiguration"
    ]
    """<p>The updated authorizer configuration value. If not specified, it will clear the current authorizer configuration of the resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdatedAuthorizerConfiguration) -> dict:
    out: dict = {}
    if "optional_value" in value:
        import capo_bedrock_agentcore_control.types.authorizer_configuration

        out["optionalValue"] = (
            capo_bedrock_agentcore_control.types.authorizer_configuration._serialize_json(
                value["optional_value"]
            )
        )
    return out
