"""Generated from Smithy shape ``com.amazonaws.bedrock#GetModelInvocationLoggingConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.logging_config


class GetModelInvocationLoggingConfigurationResponse(TypedDict, closed=True):
    logging_config: NotRequired["capo_bedrock.types.logging_config.LoggingConfig"]
    """<p>The current configuration values.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetModelInvocationLoggingConfigurationResponse:
    out: GetModelInvocationLoggingConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("loggingConfig") is not None:
        import capo_bedrock.types.logging_config

        out["logging_config"] = capo_bedrock.types.logging_config._deserialize_json(
            data["loggingConfig"]
        )
    return out
